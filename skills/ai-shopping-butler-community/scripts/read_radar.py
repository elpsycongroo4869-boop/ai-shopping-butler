"""Extract untrusted discovery leads from a local RSS 2.0 file; no network."""
import argparse, json, re, sys, unicodedata, xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlsplit

def normalize(s): return unicodedata.normalize('NFKC', s).casefold()

def read_leads(path, keywords=()):
    with Path(path).open('rb') as f: data=f.read(4*1024*1024+1)
    if len(data)>4*1024*1024: raise ValueError('RSS exceeds 4 MiB')
    # Accept only UTF-8, then inspect the same decoded text that is parsed.
    try: text=data.decode('utf-8-sig',errors='strict')
    except UnicodeDecodeError as exc: raise ValueError('RSS must be UTF-8') from exc
    if '\x00' in text: raise ValueError('RSS must be UTF-8 without NUL')
    # An XML declaration starts at the document beginning and has XML whitespace
    # after the exact target 'xml'. A processing instruction such as
    # xml-stylesheet is not a declaration. The parser validates XML syntax.
    declaration=re.match(r'\A<\?xml[ \t\r\n]+(.*?)\?>',text,re.DOTALL)
    if declaration:
        encoding=re.search(r'\bencoding\s*=\s*([\"\'])(.*?)\1',declaration.group(1),re.IGNORECASE)
        if encoding and encoding.group(2).lower() not in ('utf-8','utf8'): raise ValueError('RSS declaration must specify UTF-8')
    if '<!DOCTYPE' in text.upper() or '<!ENTITY' in text.upper(): raise ValueError('DTD/entity not allowed')
    root=ET.fromstring(text); channel=root.find('channel')
    if root.tag!='rss' or channel is None: raise ValueError('RSS 2.0 channel required')
    seen=set(); out=[]; keywords=[normalize(k) for k in keywords if k.strip()]
    for item in channel.findall('item'):
        title=item.findtext('title','').strip(); url=item.findtext('link','').strip()
        try: u=urlsplit(url)
        except ValueError: continue
        if not title or u.scheme not in ('http','https') or not u.hostname or u.username or u.password: continue
        summary=item.findtext('description','').strip()
        if keywords and not any(k in normalize(title+' '+summary) for k in keywords): continue
        key=item.findtext('guid','').strip() or url
        if key in seen: continue
        seen.add(key); out.append({'title':title,'url':url,'published_at':item.findtext('pubDate','').strip() or None,'source_claims':summary[:600]})
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('rss_file'); parser.add_argument('--keyword',action='append',default=[]); args=parser.parse_args()
    if hasattr(sys.stdout,'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')
    try: print(json.dumps({'status':'discovery_only','leads':read_leads(args.rss_file,args.keyword)},ensure_ascii=False,indent=2))
    except (OSError,ValueError,ET.ParseError) as e: parser.exit(1,str(e)+'\n')

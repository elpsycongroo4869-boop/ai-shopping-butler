"""Static/package and local RSS tests; not live model behavior tests."""
import importlib.util,json,re, tempfile, unittest, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
class PackageTests(unittest.TestCase):
 def test_manifest(self):
  a=json.loads((ROOT/'plugin.json').read_text(encoding='utf-8')); b=json.loads((ROOT/'.codex-plugin/plugin.json').read_text(encoding='utf-8')); self.assertEqual(a['name'],b['name']); self.assertEqual(a['version'],b['version']); self.assertEqual(a['version'],'0.3.3');self.assertLessEqual(len(a['extensions']['com.openai']['interface']['shortDescription']),30)
 def test_skills(self):
  for s in (ROOT/'skills').glob('*/SKILL.md'):
   t=s.read_text(encoding='utf-8'); self.assertTrue(t.startswith('---\n')); self.assertIn('name: '+s.parent.name+'\n',t);self.assertIn('description:',t)
   for path in re.findall(r'`(references/[^`]+|scripts/[^`]+)`',t):self.assertTrue((s.parent/path).exists(),path)
 def test_private_data_absent(self):
  # Generic patterns only; never encode real private identifiers in public tests.
  patterns=[r'https?://(?:drive|docs)\.google\.com/(?:drive/(?:u/\d+/)?folders/|(?:document|spreadsheets|presentation)/d/|file/d/)[\w-]+',r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-[A-Za-z0-9_-]{20,})\b',r'-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----']
  def has_sensitive(text): return any(re.search(p,text) for p in patterns)
  self.assertTrue(has_sensitive('https://docs'+'.google.com/spreadsheets/d/'+'synthetic_example_id'))
  self.assertTrue(has_sensitive('gh'+'p_'+'A'*36))
  self.assertTrue(has_sensitive('-----BEGIN '+'PRIVATE KEY-----'))
  self.assertFalse(has_sensitive('https://example.org/item'))
  for f in ROOT.rglob('*'):
   if f.is_file() and f.suffix in ('.md','.json','.yaml','.py'):
    self.assertFalse(has_sensitive(f.read_text(encoding='utf-8')),str(f))
 def test_empty_workbook(self):
  with zipfile.ZipFile(ROOT/'templates/consumption-profile-template.xlsx') as z:
   ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}; root=ET.fromstring(z.read('xl/workbook.xml'));self.assertEqual(len(root.findall('.//m:sheet',ns)),8)
   for i in range(2,9):
    x=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')); rows=x.findall('.//m:sheetData/m:row',ns);self.assertFalse(any(int(r.attrib['r'])>1 and any(c.find('m:v',ns) is not None or c.find('m:is',ns) is not None for c in r) for r in rows),i)
 def test_radar(self):
  spec=importlib.util.spec_from_file_location('radar',ROOT/'skills/ai-shopping-butler-community/scripts/read_radar.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'feed.xml';f.write_text('<rss><channel><item><title>耳机</title><link>https://example.org/item</link><guid>a</guid></item><item><title>耳机重复</title><link>https://example.org/item</link><guid>a</guid></item><item><title>耳机</title><link>file:///private</link></item></channel></rss>',encoding='utf-8');self.assertEqual(len(m.read_leads(f,['耳机'])),1);self.assertEqual(m.read_leads(f,['电视']),[]);f.write_text('<!DOCTYPE rss><rss/>',encoding='utf-8');self.assertRaises(ValueError,m.read_leads,f)
 def test_radar_encoding(self):
  spec=importlib.util.spec_from_file_location('radar',ROOT/'skills/ai-shopping-butler-community/scripts/read_radar.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
  good='<?xml version="1.0" encoding="UTF-8"?><rss><channel><item><title>耳机</title><link>https://example.org/item</link></item></channel></rss>'
  malicious='<?xml version="1.0" encoding="UTF-16"?><!DOCTYPE rss [<!ENTITY x "bad">]><rss><channel><item><title>&x;</title><link>https://example.org/item</link></item></channel></rss>'
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'feed.xml'
   for encoding in ('utf-8','utf-8-sig'):
    f.write_bytes(good.encode(encoding));self.assertEqual(m.read_leads(f)[0]['title'],'耳机')
   for encoding in ('utf-16','utf-16-le','utf-16-be','utf-32','utf-32-le','utf-32-be'):
    for payload in (good,malicious):
     f.write_bytes(payload.encode(encoding));self.assertRaises(ValueError,m.read_leads,f)
   f.write_bytes(malicious.replace('UTF-16','UTF-8').encode('utf-8'));self.assertRaises(ValueError,m.read_leads,f)
   f.write_bytes(good.replace('UTF-8','ISO-8859-1').encode('utf-8'));self.assertRaises(ValueError,m.read_leads,f)
   f.write_bytes(b'\xffinvalid');self.assertRaises(ValueError,m.read_leads,f)
 def test_radar_cli_utf8(self):
  import subprocess,sys,os
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'feed.xml';f.write_text('<rss><channel><item><title>耳机</title><link>https://example.org/item</link></item></channel></rss>',encoding='utf-8')
   result=subprocess.run([sys.executable,str(ROOT/'skills/ai-shopping-butler-community/scripts/read_radar.py'),str(f)],env={**os.environ,'PYTHONIOENCODING':'cp1252'},capture_output=True,check=True)
   self.assertEqual(json.loads(result.stdout.decode('utf-8'))['leads'][0]['title'],'耳机')
 def test_git_first_import(self):
  import shutil,subprocess,os
  if not shutil.which('git'): self.skipTest('Git unavailable; first-import gate not verified')
  with tempfile.TemporaryDirectory() as d:
   repo=Path(d); shutil.copy2(ROOT/'.gitignore',repo/'.gitignore'); (repo/'templates').mkdir()
   template='templates/consumption-profile-template.xlsx'; shutil.copy2(ROOT/template,repo/template)
   for name in ('private-record.xlsx','templates/filled.xlsx','templates/consumption-profile-template-copy.xlsx','.env','private/record.txt','userdata/record.txt'):
    f=repo/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b'fictional test only')
   def git(*args): return subprocess.run(['git',*args],cwd=repo,check=True,capture_output=True,env={**os.environ,'GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':os.devnull}).stdout
   git('init','-q');git('add','.');staged=set(git('ls-files','-z').decode('utf-8').split('\0'))- {''}
   self.assertEqual(staged,{'.gitignore',template})
 def test_git_credential_ignore(self):
  import shutil,subprocess,os
  if not shutil.which('git'): self.skipTest('Git unavailable; credential-ignore gate not verified')
  with tempfile.TemporaryDirectory() as d:
   repo=Path(d); shutil.copy2(ROOT/'.gitignore',repo/'.gitignore')
   credentials=('credentials.json','service-account.json','secrets.toml','cert.pem','signing.key','Credentials.JSON','Service-Account.JSON','Secrets.TOML','CERT.PEM','SIGNING.KEY')
   for prefix in ('','nested/'):
    for name in credentials:
     f=repo/(prefix+name);f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b'SYNTHETIC TEST PLACEHOLDER')
   for name in ('config.json','docs/example.toml','nested/example.json'):
    f=repo/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b'non-secret test placeholder')
   def git(*args): return subprocess.run(['git',*args],cwd=repo,check=True,capture_output=True,env={**os.environ,'GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':os.devnull}).stdout
   git('init','-q');git('add','.');staged=set(git('ls-files','-z').decode('utf-8').split('\0'))- {''}
   self.assertEqual(staged,{'.gitignore','config.json','docs/example.toml','nested/example.json'})
 def test_radar_stylesheet(self):
  spec=importlib.util.spec_from_file_location('radar',ROOT/'skills/ai-shopping-butler-community/scripts/read_radar.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
  pi='<?xml-stylesheet type="text/xsl" href="style.xsl" encoding="ISO-8859-1"?>'
  body='<rss><channel><item><title>耳机</title><link>https://example.org/item</link></item></channel></rss>'
  decl='<?xml version="1.0" encoding="UTF-8"?>'
  with tempfile.TemporaryDirectory() as d:
   f=Path(d)/'feed.xml'
   for prefix in (pi,decl+pi):
    for enc in ('utf-8','utf-8-sig'):
     f.write_bytes((prefix+body).encode(enc));self.assertEqual(m.read_leads(f)[0]['title'],'耳机')
   # A real non-UTF-8 declaration is still rejected, even with a stylesheet PI.
   f.write_bytes((decl.replace('UTF-8','ISO-8859-1')+pi+body).encode('utf-8'));self.assertRaises(ValueError,m.read_leads,f)
   # A stylesheet PI must not allow DTD/entity declarations past the filter.
   f.write_bytes((pi+'<!DOCTYPE rss [<!ENTITY x "bad">]>'+body).encode('utf-8'));self.assertRaises(ValueError,m.read_leads,f)
 def test_runtime_contract(self):
  t=(ROOT/'skills/ai-shopping-butler-community/references/runtime.md').read_text(encoding='utf-8');self.assertEqual(len(re.findall(r'^## [1-6]\.',t,re.M)),6)
  for s in ('🛎️','✅','⚠️','➖','基础模式','档案模式','降级模式','直达链接待核实','默认只读'):self.assertIn(s,t)
if __name__=='__main__':unittest.main(verbosity=2)

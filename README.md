# 小笨笨购物管家 · AI Shopping Butler

**站在买家这边的 AI 购物管家。** 买不熟悉的东西时，帮你看懂门道、筛掉风险高的选项。熟悉的品类，也可以请它帮你搜资料、比商品、查证据，少花时间做功课。

[V0.3.3 Public Alpha](https://github.com/elpsycongroo4869-boop/ai-shopping-butler/releases/tag/v0.3.3) · 开发早期 · [MIT 许可](LICENSE) · [怎么唤醒购物管家](#怎么唤醒购物管家)

## 六项核心能力

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/capabilities/understand-people.svg" alt="" width="36" height="36"><br>
      <strong>懂人</strong><br>
      先弄清你拿来做什么、预算多少、最在意什么。
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/capabilities/understand-products.svg" alt="" width="36" height="36"><br>
      <strong>懂商品</strong><br>
      对照型号、配置和真实评测，看看这笔钱花得值不值。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/capabilities/discover.svg" alt="" width="36" height="36"><br>
      <strong>发现</strong><br>
      大小品牌都按同样的标准比，找适合你的选择。
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/capabilities/protect.svg" alt="" width="36" height="36"><br>
      <strong>保护</strong><br>
      标出明确或疑似带货，提醒你核对低价背后的条件。
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/capabilities/insight.svg" alt="" width="36" height="36"><br>
      <strong>洞察</strong><br>
      用好懂的话解释配方、材质和设计会怎样影响使用体验。
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/capabilities/grow.svg" alt="" width="36" height="36"><br>
      <strong>成长</strong><br>
      经你允许，记下用过后的感受，下次购物时参考。
    </td>
  </tr>
</table>

## 帮你看懂，也帮你省时间

- **能力普惠**。第一次买平板，可以先问屏幕、性能、续航和手写笔里，哪些和自己的用途最相关。看懂了取舍，再决定要不要为某项配置多花钱。
- **研究效率**。已经懂电脑，可以让管家把几款候选的配置、独立评测、价格和售后条件放在一起，标出实际差别与待核实的信息。

## 社区版适合用在哪些地方？

**通用购物**覆盖数码、家电、家居、日用品和服饰搭配等。管家先了解你的需求，再研究商品证据和推广来源，最后按用途与预算解释取舍。搜索和交易信息核验依赖当前可用的工具与页面。

**洗护与护肤美妆**有一个随包提供的专项 Skill。可以请它讲清洗发水或面霜的配方、使用感和适配性，分清成分能支持的推断与实际成品反馈。

这些做法主要由 Skill 和运行手册里的规则实现。想看规则怎么写，可以读[消费研究运行手册](skills/ai-shopping-butler-community/references/runtime.md)。你也可以连接自己的 [Google 表格消费档案](#想长期使用可以建立自己的消费档案)，让购物偏好和使用反馈在以后派上用场。

## 为什么做这个项目？

制作人 rexim 有一次在淘宝搜平板，发现前三页几乎都是广告或看起来像竞价排名的结果。按他当时看到的顺序，4000 多元的平板旁边放了两款 600 元的，接着是 800 元、1800 元、500 元和 5000 元的款。在他看到的结果里，1800 元那档往往是华为。高低价交错，让中间这款一下显得特别划算。这样的价格参照在他看来很像经过设计，而第一次买平板的人，可能还没看清配置、店铺和售后，就已经被价格顺序影响了。

护肤品也有类似的难处。光看配方很难判断适不适合自己，去电商或视频平台找资料，还得分辨广告、带货和真实分享。即使找到一条认真做的评测，也可能要看很久才能找到自己关心的几句话。我们做这个管家，是想帮你把这些信息变成自己用得上的购买判断。

## 怎么开始用？

[下载完整发行 ZIP](https://github.com/elpsycongroo4869-boop/ai-shopping-butler/releases/download/v0.3.3/ai-shopping-butler-community-v0.3.3.zip)，按[安装指南](docs/SETUP.md#a0-安装与导入)导入。ZIP 可以公开下载。导入取决于你的 ChatGPT 账号或工作区是否提供相应的私有插件权限。使用上传入口时，直接选完整 ZIP，无需解压。

### 怎么唤醒购物管家

1. 切到 **Chat（普通聊天）**，新开一段聊天并选择 **AI 私人买手 · 开源实验版**。这是小笨笨购物管家在 ChatGPT 里的插件显示名。
2. 发送 **召唤私人买手**。也可以发送 **3030**。如果数字口令没触发，先确认已经选中插件，再试中文召唤语。
3. 启动后就可以说你想买什么、怎么用、愿意花多少钱。只知道一两项也可以先聊，管家会在需要时追问。

唤醒成功后，回复开头和结尾都会出现 **🛎️ 私人买手｜私人管家**。小铃铛是管家已经加载并参与回复的标识。其他项目是否准备好，要看正式唤醒时显示的七项自检：

| 自检项目 | 它会告诉你什么 |
| --- | --- |
| 主 Skill | 管家的主要规则有没有加载，当前是什么版本 |
| 运行手册 | 有没有完整读到购物和服务规则 |
| 档案连接 | 有没有连接并读取你授权的消费档案 |
| 人物档案 | 有没有读到这次购物对应的人 |
| 核心偏好 | 有没有读到你已保存的购物偏好 |
| 任务相关数据 | 这次是否读到了相关的旧物或使用反馈 |
| 核心消费规则 | 比较商品、识别推广和核实信息的规则是否已加载 |

✅ 表示实际成功，⚠️ 表示失败、只完成一部分或证据不足，➖ 表示未配置、未执行或不适用。未连接个人档案也能以基础模式购物。商品搜索是在有具体购物问题后按需使用的，能否搜索、查到什么，要看当时可用的工具和查询结果。

安装后，在 ChatGPT 的 **Chat（普通聊天）模式**里使用购物管家即可。普通聊天无需开启 Work 或 Codex，也无需购买它们的额外积分。Chat 本身及所用工具仍适用各自的使用规则。[OpenAI 插件帮助](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Work／Codex 积分说明](https://help.openai.com/en/articles/12642688-using-credits-for-flexible-usage-in-chatgpt-personal-plans)

## 可以怎么问？

- **挑平板**。「预算 1500 元，主要看视频和记笔记。先告诉我哪些指标重要，再帮我筛几款。配置、型号或店铺信息存疑的，请说清楚。」
- **比较护肤品**。「我在看这两款面霜。请用我能听懂的话解释配方和我的需求有什么关系，哪些结论还要看实际试用反馈。」
- **换掉用着不顺手的旧物**。「我的鼠标握着舒服，但三四天就要充电。帮我找手感接近、续航更长的款，也看看有什么便宜些的解决办法。」

## 想长期使用？可以建立自己的消费档案

消费档案就是一份存在你自己 Google Drive 里的 **Google 表格（Google Sheets）**。只想临时问怎么选，可以直接聊；想让管家下次也能参考你的偏好，再建表。使用 Google 账号的免费存储空间，建这份表无需额外付费。[Google 存储说明](https://support.google.com/drive/answer/6374270?hl=zh-Hans)

1. 在 ChatGPT 连接 Google Drive 后，可以直接说：**「请在我的 Google Drive 里，按这个空白模板建一份『我的消费档案』Google 表格。保留八张表和表头，把链接发给我。」** 发送时可附上[空白模板](templates/consumption-profile-template.xlsx)。
2. 打开链接确认表格建好了，再把链接发给管家，说 **「请读取这份消费档案」**。下次购物也可以发同一个链接。读到后，管家就能参考你确认过的预算取舍、偏好和使用反馈。以后要补记录时，再授权它写入并读回来确认。

能否请 AI 直接建表，取决于 ChatGPT 的 Google Drive 连接是否具备创建权限。如果创建功能不可用，自己把空白模板上传到 Google Drive、用 Google 表格打开，再把链接交给管家即可。有权读取该表时就能继续，表格可以保持私有。[详细设置](docs/SETUP.md#b-连接自己的档案可选) · [Google Drive 连接说明](https://help.openai.com/en/articles/10929079-google-drive-app-and-setup-in-chatgpt)

如果你已经有 RSS 文件，也可以用随包脚本从本地资讯提取购物线索。RSS 用法和 Python 要求见[设置指南](docs/SETUP.md#d-资源雷达与专业能力)。

## 当前版本的验证范围

- **已检查**。从 GitHub 匿名下载 ZIP，核对 SHA-256、解压 21 个文件，并在 Windows 上通过 11 项工程测试。[工程验证记录](tests/STATIC_RESULTS.md)
- **仍待验证**。其他账号导入 V0.3.3 后在 Chat 模式成功唤醒，以及 Google 表格实际读写、手机自动召唤、14 项真实行为与九窗口对照。[行为验收计划](tests/ACCEPTANCE.md)
- **取决于使用环境**。商品搜索、实时价格、库存、购买链接及档案读写，都依赖当时可用的工具和权限。V0.3.3 处于开发早期，购物决定由你做，付款也由你自己完成。项目按现状提供，更新和技术支持没有固定安排。

## 项目资料

- [安装与设置](docs/SETUP.md) · [版本变更](docs/CHANGELOG.md) · [隐私与权限](docs/PRIVACY.md)
- [参考项目及权利边界](docs/REFERENCES.md) · [MIT 许可证](LICENSE)

由 LabMem 人机协作团队制作。rexim 发起项目并负责产品方向，小笨笨（ChatGPT）负责产品设计和运行规则，小苏（Gemini）参与独立评审，Codex 负责工程协作，并根据 rexim 的口述与团队的产品说明整理本页。
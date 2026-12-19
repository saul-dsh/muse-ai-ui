<p align="center">
  <img src="assets/preview/hero.png" alt="muse-ai-ui — Muse 风格 UI 规范库、Agent Skill 与 CSS 组件库" width="100%">
</p>

<p align="center">
  <a href="README.md">English</a> | <b>简体中文</b>
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-2f7cf6?style=flat-square"></a>
  <a href="https://saul-dsh.github.io/muse-ai-ui/"><img alt="在线演示" src="https://img.shields.io/badge/demo-GitHub%20Pages-22c55e?style=flat-square"></a>
  <a href="SKILL.md"><img alt="Agent Skill" src="https://img.shields.io/badge/Agent%20Skill-SKILL.md-111827?style=flat-square"></a>
  <a href="references/windows-app.md#6-33-recheck"><img alt="Muse 6.33 关键差异复核" src="https://img.shields.io/badge/Muse-6.33%20key--diff%20review-22c55e?style=flat-square"></a>
  <a href="https://github.com/saul-dsh/muse-ai-ui/releases/tag/v0.1.0"><img alt="Release v0.1.0" src="https://img.shields.io/badge/release-v0.1.0-f59e0b?style=flat-square"></a>
  <a href="#覆盖范围"><img alt="Platforms" src="https://img.shields.io/badge/platform-Desktop%20%2B%20Mobile-0ea5e9?style=flat-square"></a>
  <a href="#核心令牌速览"><img alt="Themes" src="https://img.shields.io/badge/theme-Light%20%2F%20Dark-f59e0b?style=flat-square"></a>
</p>

<p align="center">
  <b>把 muse.ai 的界面拆成可复用的设计规范、Agent Skill 与 CSS 组件库。</b><br>
  <a href="https://saul-dsh.github.io/muse-ai-ui/">在线预览</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#覆盖范围">支持范围</a> ·
  <a href="SKILL.md">SKILL.md</a> ·
  <a href="references/evidence.md">证据等级</a> ·
  <a href="assets/demo.html">桌面端样板</a> ·
  <a href="assets/demo-mobile.html">移动端样板</a>
</p>

把 [muse.ai](https://muse.ai)（Meta 的个人 AI 助理 Muse）的 Web端、Windows桌面版与移动端界面，拆成可复用的 **Agent Skill**、设计规范与 CSS 组件库：数据来自登录态真实 DOM、计算样式与安装包静态分析，覆盖桌面三栏、移动端路由页、浅色/深色主题与多组二级页面/弹层（累计 50+ 份 DOM/样式快照，非独立页面数）。逐项覆盖、证据等级与未测缺口见 [`references/coverage.md`](references/coverage.md) 与 [`references/evidence.md`](references/evidence.md)。

> [!WARNING]
> **非官方项目**：与 Meta、muse.ai 无关联、未获赞助或背书，仅用于学习、兼容实现和设计参考。仓库不重新分发任何品牌字体、图标源文件、Lottie 源文件或品牌素材；预览图均由本仓库静态样板渲染。请勿将衍生内容冒充官方产品；详见 [`NOTICE.md`](NOTICE.md) 与 [`assets/NOTICE.md`](assets/NOTICE.md)。

## 目录

- [为什么值得用](#为什么值得用)
- [适合谁 / 不适合谁](#适合谁--不适合谁)
- [在线预览与样板](#在线预览与样板)
- [覆盖范围](#覆盖范围)
- [快速开始](#快速开始)
- [核心令牌速览](#核心令牌速览)
- [仓库里有什么](#仓库里有什么)
- [参考文档怎么读](#参考文档怎么读)
- [文案与按钮硬规则](#文案与按钮硬规则)
- [Windows桌面版专项](#windows桌面版专项)
- [版本与稳定性承诺](#版本与稳定性承诺)
- [已知边界](#已知边界)
- [贡献](#贡献)
- [许可与法律边界](#许可与法律边界)

## 为什么值得用

- **给 Agent 的 Skill，不是一份散装文档**：`SKILL.md` 按任务告诉 Agent 该读哪份参考文件，并附四条设计主线、代码落地步骤与交付前自检清单；`references/content-rules.md` 把容易翻车的文案/按钮折行/截断规则写成可直接执行的约束。
- **规范能落地成代码**：`assets/muse-tokens.css` 保留原站令牌命名，`assets/muse-kit.css` 提供 `.muse-*` 组件类，`assets/muse-windows.css` 补齐 Windows桌面壳；三个静态 HTML 样板可直接在浏览器打开对照。
- **覆盖到细节**：从78px Dock、60px 吸顶页头、分段滑块、搜索胶囊、自绘滚动条，到气泡22px角帽、按钮36/44px高度、500/300ms 底部弹层、语义线性 Lottie 微动效，都有对应数值与实现参考。
- **6.33 关键差异已静态复核**：2026-12-19重读本机 `Facebook.Muse_6.33.100.0_x64__8xx8rvfyw5nnt` 安装包，复核 Dock 与图标 Lottie、滚动条、分段控件、搜索胶囊、路由页页头与 Windows 主题桥接差异（[`复核项清单`](references/windows-app.md#6-33-recheck)）。这是静态源码复核，不是登录态逐屏截图，也不是 6.33 全量重测。

## 适合谁 / 不适合谁

**适合**

- 需要按 Muse 风格搭建桌面 Web、Windows（WebView2/WinUI/Electron/Tauri）或移动 Web AI 聊天外壳的开发者与 Agent：可直接取实测令牌、组件尺寸、动效参数和文案约束。
- 使用 Agent Skill（如 Claude Code 或其他支持 skill 的 Agent）生成界面、希望输出风格与参考产品一致的团队。
- 需要有证据分级、可测试基线的人：内容规则、可访问性、状态覆盖和证据边界都写明了来源与缺口。

**不适合**

- 想要官方 Meta 素材、字体、Logo、Lottie 文件或生产级源码的人：仓库均不包含。
- 需要原生 iOS/Android App 实现规范的人：移动端数据来自 Chromium 设备模拟下的移动 Web，不是原生 App 内部实现或真机结果。
- 想要带完整 JavaScript 行为的即用组件框架的人：本仓库提供 CSS、文档、样板 HTML 与 Python 检查器；焦点陷阱、弹层行为和 live region 接线需宿主应用按 [`references/accessibility.md`](references/accessibility.md) 实现。

## 在线预览与样板

**GitHub Pages 在线画廊**：[https://saul-dsh.github.io/muse-ai-ui/](https://saul-dsh.github.io/muse-ai-ui/) — 汇总三个样板入口、令牌色卡与快速开始片段。也可直接打开以下样板文件：

- [`assets/demo.html`](assets/demo.html) — 桌面端三栏 + Dock + 聊天气泡 + 右面板
- [`assets/demo-mobile.html`](assets/demo-mobile.html) — 移动端主聊天 390×844
- [`assets/demo-mobile-routes.html`](assets/demo-mobile-routes.html) — 移动端 `/feed`、`/ideas`、`/goals`、`/library` 与菜单

> 预览图全部由本仓库 `assets/demo*.html` 静态样板渲染生成，不是 muse.ai 原站截图，不含真实账号、头像、邮箱或品牌素材。

**桌面端 · 浅色 / 深色**

<p align="center">
  <img src="assets/preview/desktop-light.png" width="49%" alt="Muse 风格桌面端浅色样板：72px Dock、会话侧栏、聊天流与右侧面板">
  <img src="assets/preview/desktop-dark.png" width="49%" alt="Muse 风格桌面端深色样板">
</p>

<p align="center"><sub>桌面端三栏 + Dock + 聊天气泡 + 右面板 · 样板文件 <code>assets/demo.html</code></sub></p>

**移动端 · 390×844**

<p align="center">
  <img src="assets/preview/mobile-light.png" width="29%" alt="移动端主聊天浅色样板">
  &nbsp;
  <img src="assets/preview/mobile-dark.png" width="29%" alt="移动端主聊天深色样板">
</p>

<p align="center"><sub>移动端主聊天 · 浅色 / 深色 · 样板文件 <code>assets/demo-mobile.html</code></sub></p>

<p align="center">
  <img src="assets/preview/mobile-routes.png" width="84%" alt="移动端路由页样板：动态、点子、目标等页面">
</p>

<p align="center"><sub>移动端路由页：<code>/feed</code> 动态、<code>/ideas</code> 点子、<code>/goals</code> 目标 · 样板文件 <code>assets/demo-mobile-routes.html</code></sub></p>

## 覆盖范围

| 范围 | 内容 |
| --- | --- |
| Web桌面端 | 左侧72px Dock、280px 会话侧栏、聊天流、输入框、右侧形象与任务面板、旁聊/消息菜单/邀请等弹层 |
| Windows桌面版（6.22基线，6.33复核） | WinUI 3 + WebView2壳层：78px Dock、`windowControlsTopInset` 标题栏顶部留白（原生注入，兜底全应用28px/独立会话56px）、本地 Optimistic AI VF/Optimistic Mono VF 字体、首帧跟随系统深浅色、绑定 `data-hatch-windows-app` 后禁用全部移动端断点、全屏遮罩/scrim 150ms、设置主面板 `min-w-0`；6.33复核补充 Dock 语义线性 Lottie、主题三态与原生标题栏/窗口背景桥接 |
| 移动端主界面 | 60px 顶栏、聊天流、58px 输入胶囊、52px 底部标签栏、左抽屉、底部弹层与状态弹层 |
| 移动端路由页 | `/feed` 动态、`/ideas` 点子、`/goals` 目标、`/library/artifacts` 文件库 |
| 二级页面与弹层 | 设置根页 + 11个子页；文件库空间/文档/图片/视频/播客/系统文件与空间详情；空间菜单、目标选项、动态编辑、动态单元选项、点子更多菜单与详情；旁聊选项、消息菜单、对话操作菜单等 |
| 主题 | 浅色全量实测；深色覆盖主聊天、四个路由页、首批弹层，并复测设置子页、文件库、目标/动态/点子等关键二级界面 |
| 动效 | 标准/进场/强曲线、菜单弹簧曲线、路由页标题滚动缩放、底部弹层开500ms/关300ms、抽屉500/300ms、脉动点3.1s、Dock 语义线性 Lottie、减弱动效兜底 |
| 文案与溢出 | 按钮默认单行、中文2–6字/英文1–3词（硬上限8字/4词）、`.muse-btn--wrap` 两行例外、主 CTA 不截断、标题/报错/空状态写法、触屏命中区与 i18n 兜底；附 `scripts/check_content_rules.py` |
| 可访问性与状态 | 焦点陷阱、Esc 关闭、焦点归还、菜单键盘路径、聊天 `aria-live` 策略、ARIA 状态、对比度审计、减弱动效，以及 loading/error/empty/长文案/RTL 状态矩阵；见 [`references/accessibility.md`](references/accessibility.md) 与 [`references/states.md`](references/states.md) |

逐项覆盖率、证据等级与未测缺口见 [`references/coverage.md`](references/coverage.md)；证据分级定义、版本矩阵与采集方法见 [`references/evidence.md`](references/evidence.md)。

实测环境：2026-12-15/16 在 Windows Chrome 登录态 + DevTools 设备模拟 `390×844`、DPR 2、触屏 iPhone UA 采集（移动端不是 iOS/Android 真机）；深色是在真实页面强制给 `<html>` 加 `.dark` 后量测，只覆盖关键界面，未逐页复测的深色界面按语义令牌推导。Web桌面浅色数据取自真实渲染 DOM 与样式表；Windows桌面壳基线取自本机 `Facebook.Muse_6.22.0.0_x64__8xx8rvfyw5nnt` MSIX 包内 `Embed\hatch\index.html`、字体目录、i18n 与原生 `Muse.Root/Core/Auth` 程序集（静态分析）；2026-12-19在 `Facebook.Muse_6.33.100.0_x64__8xx8rvfyw5nnt` 上做关键差异静态复核，不是全量实测。原始采集快照未入库，预览图均为仓库静态样板渲染。

## 快速开始

### 1. 作为 Agent Skill 安装

把仓库放进 Agent 的用户级 skills 目录，例如 Claude Code：

```bash
git clone https://github.com/saul-dsh/muse-ai-ui.git ~/.claude/skills/muse-ai-ui
```

然后直接描述任务，例如：

- “用 `muse-ai-ui` 这个 skill 帮我复刻一个 Muse 风格的桌面聊天界面。”
- “按 `windows-app.md` 和 `muse-windows.css` 做一个 Muse for Windows 风格的78px Dock和自绘标题栏壳层。”
- “按 `muse-ai-ui` 的移动端规范写一个 390×844 的设置底部弹层，要深色兼容。”
- “参考 `muse-ai-ui` 的 tokens 和组件尺寸，把这页改成 Muse 风格。”

其他支持 skill 的 Agent 目录与触发格式不同，这里仅以 Claude Code 的路径为例。

### 2. 直接引用 CSS

**单文件合并版（推荐给生成页面）**：

```html
<link rel="stylesheet" href="dist/muse-ai-ui.min.css">
```

**带 tag 的 CDN 地址（生产环境不要用 `@main`）**：

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/saul-dsh/muse-ai-ui@v0.1.0/dist/muse-ai-ui.min.css">
```

升级时把 `v0.1.0` 换成新的发布 tag，历史见 [`CHANGELOG.md`](CHANGELOG.md)；未压缩的可读合并版为 `dist/muse-ai-ui.css`。

**或按源文件分层引入**：

```html
<link rel="stylesheet" href="assets/muse-tokens.css">
<link rel="stylesheet" href="assets/muse-kit.css">
<link rel="stylesheet" href="assets/muse-windows.css"> <!-- 仅 Windows桌面壳 -->
```

默认浅色；在 `<html>` 或任意祖先加 `.dark`（也支持 `data-theme="dark"`）切深色。Windows桌面壳还需在首帧前给 `<html>` 加 `data-hatch-windows-app`、`data-hatch-windows-host`。

最小示例：

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="dist/muse-ai-ui.min.css">
</head>
<body class="muse">
  <button class="muse-btn muse-btn--primary">新建对话</button>
  <div class="muse-bubble muse-bubble--agent">已整理好今天的待办。</div>
</body>
</html>
```

直接打开以下样板查看效果：

| 样板 | 内容 |
| --- | --- |
| [`assets/demo.html`](assets/demo.html) | 桌面端三栏 + Dock + 聊天气泡 + 右面板 |
| [`assets/demo-mobile.html`](assets/demo-mobile.html) | 移动端主聊天 390×844 |
| [`assets/demo-mobile-routes.html`](assets/demo-mobile-routes.html) | 移动端 `/feed`、`/ideas`、`/goals`、`/library` 与消息菜单 |

### 3. 生成后检查文案与按钮溢出

```bash
python scripts/sync_tokens.py --check
python scripts/build_dist.py --check
python scripts/check_content_rules.py assets/ path/to/page.html
python scripts/check_content_rules.py assets/ --json
python -m unittest discover -s tests -v
```

三个脚本只依赖 Python 标准库，要求 Python 3.9+（CI 跑 3.9/3.11/3.13）。`sync_tokens.py --check` 校验 `tokens/tokens.json` 生成的 CSS/中英文 README/文档表格没有漂移；`build_dist.py --check` 校验 `dist/` 合并样式是否与 `assets/*.css` 同步；`check_content_rules.py` 检查：

- `<button>`、`role="button"` 与 `input[type="button|submit|reset"]` 的 `<br>`、可见文案字数（`.sr-only`/`hidden` 等隐藏文本不计入）与句末标点；
- 可访问名称：仅图标按钮必须提供 `aria-label` 或能解析到非空文本的 `aria-labelledby`（不再用 `title` 兜底）；组件白名单类先查名称再豁免文案规则；
- 主 CTA（`.muse-btn--primary`、`.muse-invite__cta`）自身或内部子元素的截断类（含 `.muse-clamp-2/4`）；`.muse-btn--lg` 与 `.muse-btn--block` 不再单独视为主 CTA；
- `<img>` / `<input type="image">` 的 `alt`；内联 `white-space: normal` 是否配 `.muse-btn--wrap`；
- CSS 中 `.muse-btn` 基础选择器按源码顺序与 `!important` 计算后的最终 `white-space` 是否为 `nowrap`。

退出码：`0` 无生效 error，`1` 有 error，`2` 输入无效（路径不存在、扩展名不支持或没有可检查文件）。JSON 输出带 `schema_version: "2.0"`、`tool`、`ok`、`invalid_inputs`、`exempted` 与逐条 `results`。合理例外用同行注释豁免并写明理由，报告仍会列出被豁免项：

```html
<button class="muse-btn">这是固定品牌的长按钮 <!-- muse-check-ignore: BUTTON_LABEL_LONG | 品牌固定文案 --></button>
```

```css
.muse-btn { white-space: normal; } /* muse-check-ignore: CSS_NOWRAP | 反例演示 */
```

更完整的规则说明见 [`references/content-rules.md`](references/content-rules.md) §6。

## 核心令牌速览

<!-- TOKENS:core:start — generated from tokens/tokens.json -->

| 令牌 | 浅色 | 深色 |
| --- | --- | --- |
| 页面底色 · `--bg-primary` | `#fcfcfc` | `#181819` |
| 次级底 · `--bg-secondary` | `#f3f4f5` | `#181819` |
| 次级面 · `--fill-secondary` | `#f3f4f5` | `#28292b` |
| 主文字 · `--text-primary` | `#111112` | `#fff` |
| 次文字 · `--text-secondary` | `#00040996` | `#f2f7ff87` |
| 主操作蓝 · `--hatch-primary-action-background` | `#0064d4` | `#1793ff` |
| 危险红 · `--text-destructive` | `#c01f37` | `#fa4758` |
| 助手气泡 · `--hatch-agent-bubble-bg` | `#e9eaeb` | `#1f1f20` |
| 用户气泡 · `--chat-user-bubble` | `#cbe5ff` | `#0074e8` |

<!-- TOKENS:core:end -->

更多令牌、组件尺寸与动效参数见 [`references/tokens.md`](references/tokens.md)、[`references/components.md`](references/components.md) 与 [`references/motion.md`](references/motion.md)。令牌以 [`tokens/tokens.json`](tokens/tokens.json) 为单一数据源，修改后运行 `python scripts/sync_tokens.py` 重新生成 CSS 与文档表格；CI 会校验是否漂移。

## 仓库里有什么

```text
muse-ai-ui/
├── SKILL.md                    # Agent 入口：读文件表、30秒速查、设计主线、落地步骤、自检清单
├── README.md                   # 英文 README
├── README.zh-CN.md             # 简体中文 README（本文件）
├── index.html                  # GitHub Pages 在线画廊（样板入口、令牌、快速开始）
├── NOTICE.md                   # 非官方声明、商标与素材边界
├── CONTRIBUTING.md             # 采集、脱敏、复核与 PR 流程
├── CHANGELOG.md                # 版本记录
├── tokens/
│   └── tokens.json             # 设计令牌单一数据源：基础色板、语义色、深色覆盖、字级与文档表定义
├── references/
│   ├── tokens.md               # 颜色、字体与字级、圆角、间距、阴影、深色主题、Windows令牌差异
│   ├── evidence.md             # 证据分级（A/B/C/D/P）、采集方法、版本矩阵与方法论边界
│   ├── coverage.md             # 覆盖率矩阵：逐界面/弹层的主题、状态、证据等级与未覆盖清单
│   ├── accessibility.md        # 可访问性：焦点管理、live region、ARIA、对比度缺口、减弱动效、验收清单
│   ├── states.md               # 组件状态矩阵：默认/交互/禁用/加载/错误/空态/长文案/RTL/减弱动效
│   ├── mobile-device-checklist.md # 移动端真机验证清单（iOS Safari / Android Chrome 当前待测）
│   ├── app-layout.md           # 桌面端应用外壳与右侧任务面板布局
│   ├── windows-app.md          # Windows桌面壳：Dock、标题栏留白、字体、桥接、6.33复核
│   ├── components.md           # 按钮、输入框、气泡、分段控件、任务行、Dock图标
│   ├── content-rules.md        # 文案、按钮折行、长文本截断、触屏命中区、i18n
│   ├── motion.md               # 时长、缓动、关键帧、滚动动效、Dock Lottie、减弱动效
│   ├── mobile.md               # 移动端外壳、聊天流、输入胶囊、底栏、抽屉、弹层
│   ├── mobile-routes.md        # 四个路由页、设置11子页、文件库全视图与二级弹层
│   └── landing.md              # 营销落地页与登录面板
├── assets/
│   ├── muse-tokens.css         # 由 tokens.json 生成的浅色/深色设计令牌（勿手改）
│   ├── muse-kit.css            # 可直接用的 .muse-* 组件类与文案溢出辅助类
│   ├── muse-windows.css        # Windows桌面版补充层：78px Dock、标题栏留白、自绘标题栏
│   ├── demo.html               # 桌面端静态样板
│   ├── demo-mobile.html        # 移动端主聊天静态样板
│   ├── demo-mobile-routes.html # 移动端路由页与弹层静态样板
│   ├── NOTICE.md               # assets/ 与预览图的使用边界
│   └── preview/                # README 预览图与社交预览图
├── dist/
│   ├── muse-ai-ui.css          # 合并可读样式（生成，勿手改）
│   └── muse-ai-ui.min.css      # 合并压缩样式（生成，勿手改）
├── scripts/
│   ├── sync_tokens.py          # 从 tokens.json 生成 CSS/中英文 README/文档表格并校验漂移
│   ├── build_dist.py           # 合并 assets/*.css 到 dist/ 并校验漂移
│   └── check_content_rules.py  # 标准库检查脚本：按钮/可访问名/截断/图片alt/CSS级联检查
├── tests/
│   ├── fixtures/               # 合法、违规、CSS 覆盖与豁免样例
│   ├── test_check_content_rules.py
│   ├── test_sync_tokens.py     # 令牌生成、解析链、漂移检测与退出码测试
│   ├── test_build_dist.py      # 合并样式、压缩器与漂移测试
│   └── test_docs_links.py      # 文档链接、证据等级块、覆盖率/状态矩阵、可访问性与真机清单结构测试
├── .github/
│   ├── workflows/ci.yml        # Python 3.9/3.11/3.13 矩阵：令牌漂移 + dist 漂移 + 样板检查 + 单元测试
│   ├── workflows/pages.yml     # 部署在线画廊与样板到 GitHub Pages
│   ├── ISSUE_TEMPLATE/         # 新版本差异 / 漏检规则 / 文档错误 / 新组件表单
│   └── pull_request_template.md
├── LICENSE
```

## 参考文档怎么读

| 你正在做 | 先读 |
| --- | --- |
| 核对某条结论的来源、证据等级、采集方法或没覆盖哪些界面 | [`references/evidence.md`](references/evidence.md) + [`references/coverage.md`](references/coverage.md) |
| 写键盘焦点、弹层焦点陷阱、Esc、aria-live、ARIA、对比度与减弱动效 | [`references/accessibility.md`](references/accessibility.md) |
| 补齐 loading / error / empty / 长文案 / 中英混排 / RTL 等状态 | [`references/states.md`](references/states.md) |
| 做移动端 iOS Safari / Android Chrome 真机验收与回填 | [`references/mobile-device-checklist.md`](references/mobile-device-checklist.md) |
| 接一个 Agent 任务、不确定从哪份文件开始 | [`SKILL.md`](SKILL.md) |
| 取颜色、字号、圆角、阴影、间距 | [`references/tokens.md`](references/tokens.md) |
| 搭桌面应用外壳（Dock、侧栏、聊天列、右面板、输入框定位） | [`references/app-layout.md`](references/app-layout.md) |
| 搭 Windows桌面版壳层（WinUI/Electron/Tauri 自绘标题栏、78px Dock、标题栏留白、本地 Optimistic 字体） | [`references/windows-app.md`](references/windows-app.md) + [`assets/muse-windows.css`](assets/muse-windows.css) |
| 写按钮、输入框、气泡、分段控件、任务行、Dock 图标 | [`references/components.md`](references/components.md) |
| 写按钮/标题/提示/报错/确认弹窗文案，或处理折行/截断 | [`references/content-rules.md`](references/content-rules.md) |
| 查过渡时长、缓动、关键帧、Dock Lottie | [`references/motion.md`](references/motion.md) |
| 搭移动端外壳、聊天流、输入胶囊、底栏、抽屉、弹层 | [`references/mobile.md`](references/mobile.md) |
| 写移动端路由页、设置子页、文件库与二级弹层 | [`references/mobile-routes.md`](references/mobile-routes.md) |
| 写营销落地页或登录面板 | [`references/landing.md`](references/landing.md) |

## 文案与按钮硬规则

- **按钮只写动作**：默认单行，中文目标2–6字、英文目标1–3词；硬上限8字/4词。放不下先缩文案，或把说明移到标题/辅助文字。
- **两行只走显式例外**：禁止在按钮里写 `<br>` 或依赖自然折行；确需两行时只用 `.muse-btn--wrap`，并用 `min-height` + 上下内边距，不固定高度硬裁。
- **主 CTA 不截断**：主按钮禁止省略号截断；长文本改用 `.muse-truncate`、`.muse-clamp-2/4` 或辅助说明。
- **可访问性硬约束**：仅图标按钮必须有可访问名（`aria-label` 或能解析到非空文本的 `aria-labelledby`）；触屏命中区≥44×44px（视觉尺寸可保持24/28/32/36px）；弹层焦点陷阱、Esc 关闭、关闭后焦点归还、聊天 `aria-live` 策略与对比度边界见 [`references/accessibility.md`](references/accessibility.md)。

| 不建议 | 推荐 |
| --- | --- |
| 按钮写“确认并继续下一步操作” | 按钮写“继续”，把说明放到正文或辅助文字 |
| 按钮内用 `<br>` 强制换两行 | 缩到单行；确需两行只用 `.muse-btn--wrap` |
| 主 CTA 用省略号截断 | 主 CTA 完整显示；辅助信息截断 |
| 仅图标按钮没有可访问名 | 加 `aria-label="关闭"`，并按需扩大命中区 |

## Windows桌面版专项

- **布局**：78px Dock、顶部72px槽位留白、中段垂直居中、底部工具区贴底；`data-hatch-windows-app` 禁用移动端断点，窗口缩到768px以下仍保持桌面三栏。
- **标题栏**：WinUI 3 `AppWindowTitleBar` 自绘；顶部留白读取 `windowControlsTopInset`（原生注入，兜底全应用28px/独立会话56px），用于 Dock 轨道、独立线程/全屏页高度与浮层避让。
- **字体**：Windows宿主专属 `Optimistic AI VF` 与 `Optimistic Mono VF`；仓库不包含字体文件，缺少字体时用相同 CSS 变量回退到 `system-ui` / `ui-monospace`。
- **主题**：首帧跟随系统 `prefers-color-scheme`，支持 `system` / `light` / `dark` 三态并监听系统变化；应用内切换与系统变化都通过原生桥接同步标题栏和窗口背景，固定明暗偏好不被系统主题回调刷回。
- **动效**：全屏遮罩/quick-search scrim 固定150ms；6.33 Dock 系统导航图标为语义化线性 Lottie 微动效（60fps 约0.85–1.08s，进入整行/聚焦触发，播放中不打断）。

复刻步骤、原生桥接字段与自检清单见 [`references/windows-app.md`](references/windows-app.md)。

## 版本与稳定性承诺

- **稳定公开接口**：`assets/muse-kit.css` 与 `assets/muse-windows.css` 中已存在的 `.muse-*` 类（如 `.muse`、`.muse-btn`、`.muse-btn--primary`、`.muse-btn--ghost`、`.muse-iconbtn`、`.muse-input`、`.muse-composer`、`.muse-bubble`、`.muse-row`、`.muse-seg`、`.muse-dock`、`.muse-topbar`、`.muse-tabbar`、`.muse-sheet`、`.muse-listcell`、`.muse-route__*`、`.muse-lib-*`、`.muse-dock--windows`）与 `tokens/tokens.json` 定义的 CSS 自定义属性是受支持 API。破坏性改名只发生在 1.0 后的大版本，或 1.0 前的 `0.x` 次版本，并写入 [`CHANGELOG.md`](CHANGELOG.md)。
- **默认只做增量**：新变体与新令牌进次版本；证据变化（A/B 级复测或已记录冲突）允许修正令牌数值，但会在变更记录和证据文档中注明。
- **内部 / 不稳定部分**：非 `.muse-` 前缀的辅助类、仅样板使用的标记、样板 `data-*` 钩子以及 `assets/demo*.html` 内部的精确 DOM 结构不属于 API，可能随文档更新变化。
- **生成文件**：`assets/muse-tokens.css`、`dist/muse-ai-ui.css`、`dist/muse-ai-ui.min.css` 以及中英文 README、`references/tokens.md` 中的令牌表均为生成产物，不要手改；改 `tokens/tokens.json` 或 `assets/muse-kit.css` / `assets/muse-windows.css` 后重新生成。
- **固定 tag 引用**：CDN 或 clone 用于生产时使用发布 tag（如 `@v0.1.0`），不要用 `@main`。

## 已知边界

- 逐项覆盖率、证据等级与完整未覆盖清单见 [`references/coverage.md`](references/coverage.md) 与 [`references/evidence.md`](references/evidence.md)；本段只是摘要。
- 移动端数值来自 Chromium 390×844 设备模拟，不是 iOS Safari/Android Chrome 真机；手机原生 App 不在范围，安全区/软键盘为换算与模拟结论。真机验证分栏、执行步骤与待填记录见 [`references/mobile-device-checklist.md`](references/mobile-device-checklist.md)，当前 iOS Safari / Android Chrome 两栏均为“未测”。
- Windows桌面版数值来自 `Facebook.Muse 6.22.0.0` MSIX 静态基线 + `6.33.100.0` 关键差异复核（静态源码，复核项见 [`windows-app.md` §13](references/windows-app.md#6-33-recheck)），不是登录态逐屏截图，也不是 6.33 全量重测；原生 WinUI 登录/引导/错误恢复页不在 Web Hatch 令牌体系内；包内 Optimistic 字体文件与 Meta 图标资源不随仓库分发，复刻时需自备或使用系统字体回退。详见 [`references/windows-app.md`](references/windows-app.md) §12。
- 深色数据主要通过真实页面强制加 `.dark` 量测，只覆盖关键界面；未逐页复测的二级界面为令牌推导，不等同于设置菜单切换、持久化与系统主题监听路径。
- 未覆盖：设置「退出」确认弹层（刻意未点，避免退出登录态）；浏览器权限选择弹层、连接器授权流程；除「创建空间」外其他创建按钮的完整创建流程；图片 tile 的 context menu、空间「移到资源库」执行后的页面；目标类别点击后的聊天预填；动态卡片内链接/图片全屏页；hover/active/pressed 过渡帧；键盘焦点管理/减弱动效运行时验证；非中文界面文案差异。各组件的状态补齐规则已写入 [`references/states.md`](references/states.md)，焦点/live region/对比度规则已写入 [`references/accessibility.md`](references/accessibility.md)，但它们属于 P 级规范要求或对标核验，运行时焦点陷阱、Esc、焦点归还、读屏播报与多宽度渲染仍待浏览器自动化补测。
- 可访问性对比度按 sRGB 相对亮度手算：浅色三级/四级文字、深色三级文字与深色主按钮白字（`#fff` on `#1793ff`，约3.16:1）不达 WCAG 2.2 AA 普通文字4.5:1；三级/四级只用于占位/非关键辅助，深色主按钮处理方案见 [`references/accessibility.md`](references/accessibility.md) §6。
- 这是 2026-12-15/16 的页面快照，Windows桌面版补充至 2026-12-19 的 6.33 关键差异复核。muse.ai 后续改版后，以实际页面为准更新本仓库。
- `references/content-rules.md` 的证据等级为 P（项目自定规范），不是 muse.ai 原站文案实测；默认采用按钮单行路线，两行只走 `.muse-btn--wrap` 显式例外。
- 文档中花括号 `{...}` 的日期、百分比、设备名、助手名、服务域名等均为脱敏占位；原始采集快照未入库，不含任何账号凭证、Cookie 或真实个人数据；预览图均为仓库静态样板渲染，不是原站截图。

## 贡献

欢迎 Issue 和 PR：补充新页面/新弹层的实测、同步 Muse 新版本差异、扩充静态样板或改进检查脚本。请使用 `.github/ISSUE_TEMPLATE/` 下的 Issue 表单，并在提交 PR 前阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md)（采集环境、脱敏与证据复核流程）。改令牌只改 `tokens/tokens.json` 并运行 `python scripts/sync_tokens.py`；改组件 CSS 后运行 `python scripts/build_dist.py`；不要手改生成文件。提交前请运行：

```bash
python scripts/sync_tokens.py --check
python scripts/build_dist.py --check
python scripts/check_content_rules.py assets/
python -m unittest discover -s tests -v
```

并在 PR 里写清采集版本、环境、复现路径与检查命令输出；脚本规则变更需同步更新 `tests/` 与 `references/content-rules.md` §6，令牌变更需同步更新 `tokens/tokens.json`，新增或复测界面需按 `references/evidence.md` 标注证据等级并更新 `references/coverage.md`。

## 许可与法律边界

- 本仓库的文档、CSS 与示例代码采用 [MIT License](LICENSE)。
- **非官方**：与 Meta、muse.ai 无关联、未获赞助或背书。“muse.ai”“Muse”等名称与相关标识归其权利人所有；MIT 许可不授予任何品牌素材权利。
- **不重新分发品牌素材**：仓库不包含字体文件、图标源文件、Lottie 源文件、Logo、官方截图或原始账号数据；预览图由本仓库静态样板渲染。详见 [`NOTICE.md`](NOTICE.md) 与 [`assets/NOTICE.md`](assets/NOTICE.md)。2026-12-19 的 Windows 复核仅为兼容性参考的静态分析。
- 如权利人认为仓库某部分超出合理参考范围，请通过 Issue 或维护者联系方式告知，我们会及时移除。

README 版面参考了社区流行的 [Best-README-Template](https://github.com/othneildrew/Best-README-Template)、[Standard Readme](https://github.com/richardlitt/standard-readme) 与 [VitePress](https://vitepress.dev/) / [Starlight](https://starlight.astro.build/) 的首页结构。
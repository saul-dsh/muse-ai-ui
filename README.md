# muse-ai-ui

把 [muse.ai](https://muse.ai)（Meta 的个人 AI 助理 Muse）Web端与Windows桌面版界面拆成可复用的 **Agent Skill** 和现成 CSS：数据来自登录态真实 DOM与计算样式，覆盖桌面端、移动端、浅色/深色主题、四个路由页以及50+个二级页面和弹层；另含 Muse for Windows 6.22.0.0 安装包的桌面壳规范。

> 非 Meta 官方项目，与 muse.ai / Meta 无关联、未获背书。仓库内容仅用于学习、兼容实现和设计参考；muse.ai 的界面、名称与标识归其权利人所有，请勿直接搬运品牌素材或用于冒充官方产品。

## 这是什么

- **一个完整的设计规范库**：设计令牌、布局骨架、按钮/输入框/气泡/卡片/列表规格、字号层级、圆角、间距、阴影、动效曲线与关键帧，以及按钮文案、长文本溢出、国际化与截断硬规则。
- **给 Agent 用的 Skill**：`SKILL.md` 按任务告诉 Agent 该读哪份参考文件，并附四条设计主线、代码落地步骤和交付前自检清单；`references/content-rules.md` 提供可直接执行的文案与布局约束。
- **可以落地的文件**：`assets/muse-tokens.css` 保留原站令牌命名；`assets/muse-kit.css` 提供 `.muse-*` 组件类（含 `.muse-btn--wrap`、`.muse-truncate`、`.muse-clamp-2/4`、`.muse-hit-44`）；Windows桌面壳补充层 `assets/muse-windows.css` 提供78px Dock、标题栏留白、本地Optimistic字体变量与自绘标题栏工具类；三个静态 HTML 样板可直接在浏览器打开对照；`scripts/check_content_rules.py` 用标准库检查按钮折行、超长文案、图标按钮可访问名和主 CTA 截断。

## 覆盖范围

| 范围 | 内容 |
| --- | --- |
| Web桌面端 | 左侧72px Dock、280px 会话侧栏、聊天流、输入框、右侧形象与任务面板、旁聊/消息菜单/邀请等弹层 |
| Windows桌面版（6.22.0.0） | WinUI 3 + WebView2壳层：78px Dock、`windowControlsTopInset`标题栏顶部留白（原生注入，兜底全应用28px/独立会话56px）、本地Optimistic AI VF/Optimistic Mono VF字体、首帧跟随系统深浅色、绑定`data-hatch-windows-app`后禁用全部移动端断点、全屏遮罩/scrim 150ms、设置主面板`min-w-0`、Windows开机启动/快捷键/系统设置项、原生桥接字段与权限 |
| 移动端主界面 | 60px 顶栏、聊天流、58px 输入胶囊、52px 底部标签栏、左抽屉、底部弹层与状态弹层 |
| 移动端路由页 | `/feed` 动态、`/ideas` 点子、`/goals` 目标、`/library/artifacts` 文件库 |
| 二级页面与弹层 | 设置根页 + 11 个子页；文件库空间/文档/图片/视频/播客/系统文件与空间详情；空间菜单、目标选项、动态编辑、动态单元选项、点子更多菜单与详情；旁聊选项、消息菜单、对话操作菜单等 |
| 主题 | 浅色全量实测；深色覆盖主聊天、四个路由页、首批弹层，并复测设置子页、文件库、目标/动态/点子等关键二级界面 |
| 动效 | 标准/进场/强曲线、菜单弹簧曲线、路由页标题滚动缩放、底部弹层开 500ms/关 300ms、抽屉 500/300ms、脉动点 3.1s、减弱动效兜底 |
| 文案与溢出 | 按钮默认单行、中文2–6字/英文1–3词（硬上限8字/4词）、`.muse-btn--wrap` 两行例外、主 CTA 不截断、标题/报错/空状态写法、触屏命中区与 i18n 兜底；附 `scripts/check_content_rules.py` |

实测环境：Windows Chrome 登录态 + DevTools 设备模拟 `390×844`、DPR 2、触屏 iPhone UA；深色在真实页面给 `<html>` 加 `.dark` 后直接量测。Web桌面数据取自真实渲染 DOM 与样式表；Windows桌面壳数据取自本机安装的 `Facebook.Muse_6.22.0.0_x64__8xx8rvfyw5nnt` MSIX 包内 `Embed\hatch\index.html`、字体目录、i18n 与原生 `Muse.Root/Core/Auth` 程序集（静态分析）。采集日期：2026-12-15/16。

## 快速使用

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

### 2. 直接引用 CSS

```html
<link rel="stylesheet" href="assets/muse-tokens.css">
<link rel="stylesheet" href="assets/muse-kit.css">
```

默认浅色；在 `<html>` 或任意祖先加 `.dark`（也支持 `data-theme="dark"`）切深色。Windows桌面壳再引入 `assets/muse-windows.css`，并在首帧前给 `<html>` 加 `data-hatch-windows-app`、`data-hatch-windows-host`。直接打开以下样板查看效果：

- `assets/demo.html`：桌面端三栏 + Dock + 聊天气泡 + 右面板
- `assets/demo-mobile.html`：移动端主聊天 390×844
- `assets/demo-mobile-routes.html`：移动端 /feed、/ideas、/goals、/library 与消息菜单

### 3. 生成后检查文案与按钮溢出

```bash
python scripts/check_content_rules.py assets/ path/to/page.html
```

脚本只用 Python 标准库，检查按钮内 `<br>`、超长文案、仅图标按钮缺少可访问名、按钮内联 `white-space: normal` 未走 `.muse-btn--wrap`、主 CTA 使用省略/截断类，以及 `.muse-btn` 是否缺少 `white-space: nowrap`。有 error 时退出码为 1，可以直接接进 CI 或交付前检查。

## 目录

| 路径 | 内容 |
| --- | --- |
| `SKILL.md` | Agent 入口：读文件表、30 秒速查、设计语言四条主线、落地步骤、自检清单、边界 |
| `references/tokens.md` | 颜色、字体与字级、圆角、间距、阴影、深色主题、Windows桌面版令牌差异 |
| `references/app-layout.md` | 桌面端应用外壳与右侧任务面板布局（含Windows桌面版Dock/断点差异提示） |
| `references/windows-app.md` | Muse for Windows 6.22.0.0壳层规范：宿主标记、本地Optimistic字体、WinUI标题栏与`windowControlsTopInset`、78px Dock、强制桌面布局、Windows设置项、原生桥接、复刻步骤与自检 |
| `references/components.md` | 按钮、输入框、气泡、分段控件、任务行、Dock 图标等（含Windows桌面版补充） |
| `references/content-rules.md` | 按钮/标题/提示/报错文案，单行与两行例外、长文本截断、触屏命中区、i18n 与自检清单 |
| `references/motion.md` | 时长、缓动、关键帧、滚动动效、减弱动效 |
| `references/mobile.md` | 移动端应用外壳、聊天流、输入胶囊、底栏、抽屉、弹层 |
| `references/mobile-routes.md` | 移动端路由页、设置子页、文件库全视图与二级弹层实测（§1–§14） |
| `references/landing.md` | 营销落地页与登录面板 |
| `assets/muse-tokens.css` | 浅色/深色设计令牌 |
| `assets/muse-kit.css` | 可直接用的 `.muse-*` 组件类，含移动端路由页与二级弹层补充类、`.muse-btn--wrap` 与文案溢出辅助类 |
| `assets/muse-windows.css` | Windows桌面版补充层：78px Dock、标题栏留白变量、自绘标题栏工具类、Optimistic字体变量、150ms遮罩与设置面板`min-width:0` |
| `scripts/check_content_rules.py` | 标准库检查脚本：按钮折行/超长文案/图标按钮可访问名/主 CTA 截断/CSS nowrap |
| `assets/demo*.html` | 桌面端、移动端、移动端路由页三个静态样板 |

## 核心令牌速览

| 令牌 | 浅色 | 深色 |
| --- | --- | --- |
| 页面底色 | `#fcfcfc` | `#181819` |
| 次级面 | `#f3f4f5` | `#28292b` |
| 主文字 | `#111112` | `#ffffff` |
| 次文字 | `rgba(0,4,9,.59)` | `rgba(242,247,255,.53)` |
| 主操作蓝 | `#0064d4` | `#1793ff` |
| 危险红 | `#c01f37` | `#fa4758` |
| 助手气泡 | `#ffffff` | `#1f1f20` |
| 用户气泡 | `#cbe5ff` | `#0074e8` |

更多令牌、组件尺寸与动效参数见 `references/`。

## 已知边界

- 手机原生 App 不在范围，所有移动端数值来自 Chromium 设备模拟，不是 iOS 真机。
- Windows桌面版数值来自 `Facebook.Muse 6.22.0.0` MSIX 包静态源码，不是登录态逐屏截图；原生WinUI登录/引导/错误恢复页不在Web Hatch令牌体系内；包内Optimistic字体文件与Meta图标资源不随仓库分发，复刻时需自备或使用系统字体回退。详见 `references/windows-app.md` §12。
- 未覆盖：设置「退出」确认弹层（刻意未点，避免退出登录态）；浏览器权限选择弹层、连接器授权流程；除「创建空间」外其他创建按钮的完整创建流程；图片 tile 的 context menu、空间「移到资源库」执行后的页面；目标类别点击后的聊天预填；动态卡片内链接/图片全屏页；hover/active 过渡帧；非中文界面文案差异。
- 这是 2026-12-16 的页面快照。muse.ai 后续改版后，以实际页面为准更新本仓库。
- `references/content-rules.md` 是为 AI 生成补充的项目约束，不是 muse.ai 原站文案实测；默认采用按钮单行路线，两行只走 `.muse-btn--wrap` 显式例外。
- 文档中花括号 `{...}` 的日期、百分比、设备名、助手名、服务域名等均为脱敏占位；不含任何账号凭证、Cookie 或真实个人数据。

## 许可

本仓库的文档、CSS 与示例代码采用 [MIT License](LICENSE)。第三方名称与界面设计相关权利归其各自权利人所有。
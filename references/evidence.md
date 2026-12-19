# 证据分级、采集方法与版本矩阵

本仓库把“muse.ai 原站实际长什么样”和“本仓库为生成界面补充的规则”分开记录。引用任何数值前，先看它属于哪一级证据，不要把推断或项目规范当成原站实测。

## 1. 证据等级

| 等级 | 名称 | 含义 | 本仓库典型来源 | 能证明什么 / 不能证明什么 |
| --- | --- | --- | --- | --- |
| **A** | 登录态渲染实测 | 登录态真实页面上的 `DOM`、`getComputedStyle`、`getBoundingClientRect` 数值 | Web桌面 2026-12-15/16；移动端 2026-12-16（Chromium 模拟） | 证明采集日期、视口、主题和页面状态下的渲染结果；不能自动覆盖未采集的页面、状态或平台 |
| **B** | 原站源码实测 | 线上 CSS/JS 包、SSR 文本、真实类名串、关键帧 | `2m8dosk9fx5kc.css` 等样式分包、`landing-*` 样式、关键帧规则 | 证明类名、令牌和规则存在于源码；不等于所有运行时状态都已复现 |
| **C** | 安装包静态分析 | 本机 MSIX 包内前端文件、字体目录、i18n、AppxManifest、原生程序集可读字符串，以及从包内反解的 Lottie JSON | Windows桌面版 6.22 基线、6.33 关键差异复核 | 证明安装包静态代码和结构；不是登录态逐屏截图，不能替代真机交互验证 |
| **D** | 推断 / 外推 | 用同一套语义令牌或同族界面推导出的未逐页复测值 | 未逐页复测的深色二级界面、安全区/软键盘换算、跨端复用令牌 | 只能作为实现起点；文档中应标明“推导/未逐页复测”，引用时不得当作 A 级实测 |
| **P** | 项目自定规范 | 本仓库为 AI 生成界面设定的硬约束 | `content-rules.md`、`check_content_rules.py`、`sync_tokens.py` 的规则 | 是本仓库规则，不是 muse.ai 原站行为；与真实项目需求冲突时，以用户明确要求为准 |

冲突处理顺序：**用户明确要求 > A 级同条件实测 > B/C 级源码证据 > D 级推断 > P 级默认规范**。A 与 B/C 冲突时先检查版本、主题切换方式和页面状态，不要混写成“实测”。

## 2. 采集与复核版本矩阵

| 范围 | 采集 / 复核日期 | 目标版本与环境 | 采集方法 | 等级 | 覆盖与限制 |
| --- | --- | --- | --- | --- | --- |
| Web桌面端主界面 | 2026-12-15；深色关键界面 2026-12-16 复测 | muse.ai 登录态桌面 Web，Windows Chrome（1440×900 参考视口） | 真实 DOM + 计算样式 + 线上样式分包；深色在真实页面强制加 `.dark` 后量测 | A + B | 浅色主外壳与组件为主；深色只复测关键界面；键盘焦点、减弱动效未逐页实测 |
| 落地页 / 未登录页 | 2026-12-15 | muse.ai 未登录首页 | SSR 文本、类名、`landing-*` 样式、GSAP 规则 | B | 未做逐断点渲染截图实测 |
| 移动端 Web | 2026-12-15/16 | muse.ai 登录态移动 Web；Chrome DevTools 设备模拟 390×844、DPR 2、触屏、iPhone UA；无头 Chrome 量测 | 渲染 DOM + `getBoundingClientRect`/`getComputedStyle`；深色在真 Chrome 强制 `.dark` 后量测 | A + B（模拟环境） | 不是 iOS Safari / Android Chrome 真机；累计 50+ 份 DOM/样式快照，不是 50+ 个独立页面；未逐页复测项见 `coverage.md` |
| 可访问性与交互状态规则 | 2026-12-19 文档复核 | 原站源码/DOM 可见规则 + 仓库组件样板（Chromium 模拟） | 原站源码焦点/ARIA/Radix 用法；WCAG 2.2 AA 按 sRGB 相对亮度手算对比度；焦点陷阱、live region、RTL、状态补齐按 P 级写入 `accessibility.md`、`states.md` | B + D + P | 运行时焦点陷阱、Esc、焦点归还、读屏播报、多宽度渲染尚未自动化验证；详见 [`accessibility.md`](accessibility.md)、[`states.md`](states.md) |
| 移动端真机（iOS Safari / Android Chrome） | 待测 | 真机设备待提供 | [`mobile-device-checklist.md`](mobile-device-checklist.md) 的步骤与记录模板 | 未测（当前仅 D 级换算） | 在回填真机结果前，不得写成 A 级实测 |
| Windows桌面版 | 基线 2026-12-16；关键差异复核 2026-12-19 | 本机 `Facebook.Muse_6.22.0.0_x64__8xx8rvfyw5nnt`；复核包 `Facebook.Muse_6.33.100.0_x64__8xx8rvfyw5nnt` | 静态解析 MSIX 包内 `Embed\hatch\index.html`、字体、i18n、`AppxManifest.xml` 与 `Muse.Root/Core/Auth` 程序集字符串；6.33 复核前端差异项 | C | 没有登录态逐屏截图；6.33 只做关键差异复核，不是全量重测；UIA、高对比度、多显示器 DPI 等未覆盖 |
| 项目规则与工具 | 随仓库维护 | `muse-ai-ui` 仓库 `main`；工具版本见各脚本 `--version` | 规则文档 + 自动检查 + 单元测试 | P | 不是原站实测；仓库尚未发布 npm 包或语义化版本 tag |

## 3. 方法论边界（必须一起引用）

- **深色主题**：A 级深色数据是在真实页面给 `<html>` 强制加 `.dark`、去掉 `.light` 并设 `color-scheme: dark` 后量测，验证的是令牌覆盖后的计算结果；它不是通过 muse.ai 设置菜单切换、等待持久化、触发系统主题监听的完整路径。Windows 的首帧主题、三态与标题栏桥接来自 C 级静态代码，未在真机上录屏验证系统主题来回切换。
- **“50+ 份”口径**：采集日志里的 50+ 指 DOM/样式快照份数（同一页面在不同状态、弹层、轮次重复计数），不是 50+ 个独立页面。逐项覆盖按 `coverage.md` 的界面/弹层组核对。
- **原始证据不入库**：原始 DOM/截图含账号文案、头像、邮箱等个人数据，且体积大，仓库只保留脱敏后的数值、类名和复现步骤。`assets/preview/*.png` 全部由本仓库 `assets/demo*.html` 静态样板渲染，不是 muse.ai 原站截图，也不含真实账号信息或品牌素材。
- **移动端不是真机**：所有 390×844 数据来自 Chromium 设备模拟与无头 Chrome 量测；安全区、软键盘、`interactive-widget`、手势关闭只做到 `env()` 换算和模拟结论，没有 iOS Safari / Android Chrome 真机对比。真机分栏、执行步骤和回填规则见 [`mobile-device-checklist.md`](mobile-device-checklist.md)，当前两栏均为“未测”。
- **可访问性是分层结论**：原站 CSS/DOM 里能读到的焦点样式、ARIA 角色、Radix 用法属于 B 级；焦点陷阱、Esc 关闭、焦点归还、聊天 `aria-live` 策略、键盘顺序、WCAG 对比度缺口、RTL 与状态补齐写在 [`accessibility.md`](accessibility.md) 和 [`states.md`](states.md)，属于 P 级规范要求或对标核验，不是原站运行时实测。对比度数值为按 sRGB 相对亮度手算的近似值；其中深色主按钮白字（`#fff` on `#1793ff`，约3.16:1）不达 WCAG 2.2 AA 普通文字4.5:1，三级/四级文字也仅适合占位/非关键辅助，处理方案见 `accessibility.md` §6。
- **状态覆盖不等于组件覆盖**：键盘焦点管理（焦点陷阱、关闭后归还、Esc、`aria-expanded`/`aria-modal`/`aria-live`）、减弱动效运行时行为、hover/active/pressed 过渡帧大多只在原站 CSS 里读到规则（B 级），尚未逐页做交互或浏览器自动验证；`coverage.md` 中 `○` 表示“源码可见规则”，不是运行时通过。各组状态矩阵见 [`states.md`](states.md)。
- **Windows 复核范围**：6.22 是首次解析基线；6.33 复核项与结论见 `windows-app.md` §13。包内前端仍由 WebView2 承载，原生 WinUI 登录/首次引导/错误恢复页不在 Hatch 令牌体系内。
- **未覆盖清单**：以 `coverage.md` 为准。该矩阵是当前维护入口，其他文档末尾的“边界”段落是历史摘要。

## 4. 维护约定

1. 新增或修改数值时，在文档开头或该条目前标注证据等级（A/B/C/D/P）；A/B 级写清日期、环境或选择器，C 级写清包版本与文件路径，D 级写明“推导/未逐页复测”，P 级写明约束理由。
2. 证据等级升级（例如 D → A）必须记录新的复核日期与范围；只改了未复核部分时，不要顺手把整份文档标成“已复核”。
3. 修改令牌只改 `tokens/tokens.json`，再运行 `python scripts/sync_tokens.py`；生成的 CSS/README/文档表由 `sync_tokens.py --check` 在 CI 校验。
4. 发现文档与证据冲突时，Issue/PR 里附上采集版本、环境、页面状态、选择器和期望数值，避免只写“看起来不对”。
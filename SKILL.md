---
name: muse-ai-ui
description: muse.ai（Meta 的个人 AI 助理 Muse）Web端与Windows桌面版UI规范库：桌面端与移动端两套应用外壳、Windows桌面版壳层差异（78px Dock、标题栏顶部留白、Optimistic本地字体、锁定桌面布局）、设计令牌（浅色/深色）、聊天气泡/输入框/Dock/侧栏/底部标签栏/左抽屉/底部弹层/任务列表等组件规格、动效与缓动参数、落地页排版与营销区块。当需要复刻 Muse 风格界面、设计或改版 Muse 类 AI Agent 网页或Windows桌面壳（Web桌面：左侧72px Dock、会话侧栏、聊天流、右侧形象与任务面板；Windows桌面应用：78px Dock、窗口顶部留白、强制桌面布局；手机：60px 顶栏、底部标签栏、输入胶囊、Sheet 抽屉与弹层）、写对应 CSS/HTML，或对齐 Muse 的气泡圆角、按钮尺寸、字号层级、动效曲线、按钮文案与长文本溢出硬规则时使用。Use when building, replicating, or restyling a Muse-style AI agent web UI on desktop or mobile or its Windows desktop shell (tokens, layout, components, motion, landing page, Windows titlebar inset, Optimistic AI fonts).
---

# Muse UI 规范（muse.ai）

数据来源：2026-12-15 抓取 muse.ai 公开 CSS/JS 与登录态桌面渲染 DOM；2026-12-16 用本机 Chrome 登录态 + DevTools 设备模拟（390×844）抓取移动端主聊天/抽屉/更多/状态、/feed、/ideas、/goals、/library/artifacts 四个路由页与首批 5 个浮层；同日在真 Chrome 继续抓取设置 11 个二级子页、文件库全部视图（文档/图片/视频/播客/系统文件/空间详情）、空间下拉与选项菜单、目标头部/行选项、动态版块编辑与单元选项、点子更多菜单与详情共 50+ 份实时 DOM，并现场切 `.dark` 对关键二级界面复测；关键帧取自当日 CSS 分包。2026-12-16 另静态解析本机安装的 Muse for Windows 6.22.0.0 MSIX 包（`Embed\hatch\index.html`、`Assets\Fonts`、原生 `Muse.Root/Core/Auth` 程序集与清单）补齐 Windows 桌面壳规范；2026-12-19 复核更新后的 `Facebook.Muse_6.33.100.0` 安装包（同一路径结构）关键令牌、Dock、滚动条、分段控件与路由页，结论未变、Dock 6.33 细节已并入下表。所有数值来自 A/B/C 级证据或明确标注的推导/项目规范，不是目测；证据等级（A/B/C/D/P）、版本矩阵与逐项覆盖见 `references/evidence.md`、`references/coverage.md`，累计“50+份”指 DOM/样式快照份数而非独立页面数。

**读哪个文件**

| 要做的事 | 读 |
| --- | --- |
| 取颜色、字号、圆角、阴影、间距 | `references/tokens.md`；改令牌数值只改 `tokens/tokens.json` 再运行 `python scripts/sync_tokens.py` |
| 核对证据等级、采集方法、覆盖矩阵与未测缺口 | `references/evidence.md` + `references/coverage.md` |
| 键盘焦点、弹层焦点陷阱/Esc/焦点归还、aria-live、ARIA、对比度与减弱动效 | `references/accessibility.md` |
| 补组件的 loading / error / empty / 长文案 / 中英混排 / RTL / 减弱动效状态 | `references/states.md` |
| 移动端 iOS Safari / Android Chrome 真机验收、记录与回填 | `references/mobile-device-checklist.md` |
| 搭桌面应用外壳（Dock、侧栏、聊天列、右面板、输入框定位） | `references/app-layout.md` |
| 搭 Windows 桌面版壳层（WinUI/Electron/Tauri 自绘标题栏、78px Dock、标题栏顶部留白、本地 Optimistic 字体、强制桌面布局、Windows 设置项与原生桥接） | `references/windows-app.md` + `assets/muse-windows.css` |
| 按钮、输入框、气泡、分段控件、任务行、Dock 图标等规格 | `references/components.md` |
| 按钮/标题/提示/报错/确认弹窗文案，按钮折行、长文本、i18n 与截断规则 | `references/content-rules.md` |
| 自动检查按钮文案、折行、无障碍名与主 CTA 截断 | `scripts/check_content_rules.py`（`python scripts/check_content_rules.py <文件或目录>`） |
| 过渡时长、缓动、关键帧、滚动动效、减弱动效 | `references/motion.md` |
| 搭移动端应用外壳（顶栏、聊天流、输入胶囊、底栏、左抽屉、底部弹层） | `references/mobile.md` |
| 移动端路由页（动态流、点子列表、目标、资源库）与二级页/弹层（设置根页+11 子页、文件库全视图与空间详情、空间/目标/动态/点子菜单与详情） | `references/mobile-routes.md` §1–§14 |
| 落地页（营销页、登录面板）结构、字号断点、按钮 | `references/landing.md` |
| 直接拿现成 CSS | 单文件合并版 `dist/muse-ai-ui.min.css`（或可读版 `dist/muse-ai-ui.css`）；分层源文件 `assets/muse-tokens.css`、`assets/muse-kit.css`（含 `.muse-mobile` 相关类，以及路由页/二级弹层的 `.muse-route*`、`.muse-feed*`、`.muse-idea*`、`.muse-goal*`、`.muse-lib*`、`.muse-invite*`、`.muse-reactions*`、`.muse-menupop*`）；Windows桌面版补充层 `assets/muse-windows.css`；样板：`assets/demo.html`（桌面）、`assets/demo-mobile.html`（手机390×844主聊天）、`assets/demo-mobile-routes.html`（手机路由页+弹层）；在线画廊 `index.html` |

## 30 秒速查（最常被问的硬数字）

- 底色：浅色 `#fcfcfc`（off-white），次级面 `#f3f4f5`；深色底 `#181819`，面板 `#28292b`。Web默认浅色；**Windows桌面版首帧跟随系统 `prefers-color-scheme`**，原生可再切浅/深。
- 强调色：`#0064d4`（blue-650），悬停 `#004eab`，深色模式 `#4b93ff`。
- 主文字 `#111112`；次文字 `rgba(0,4,9,.59)`（`#00040996`）；三级 `rgba(0,7,17,.37)`。
- 圆角体系是「像素直写」：`rounded-N` = N px（4/6/8/10/12/16/18/20/22/24/28/32…），胶囊是 `rounded-full`。**不是** Tailwind 的 rem 圆角。
- 间距基数 4px（`--spacing: 4px`），`h-9`=36、`h-11`=44、`h-12`=48、`size-6`=24、`size-7`=28、`size-8`=32、`size-9`=36、`size-10`=40、`size-14`=56。
- 按钮：普通胶囊高 36px（`h-9 px-3.5 rounded-full text-subheadline-medium`），主提交高 44px（`h-11 w-full text-body-medium`），图标圆钮 24/28/32/36px（`size-6/7/8/9`）。悬停用 `brightness(.95)`、按下 `brightness(.90/.965)`，不改背景色。
- 文案：按钮只写动作，默认单行不折行；中文2–6字、英文1–3词（硬上限8字/4词）；放不下先缩文案或把说明移到标题/辅助文字；只有显式 `.muse-btn--wrap` 才允许两行。
- 聊天气泡：四角 22px，并用 `min(22px, 60%)` 做「角帽」；用户气泡浅色 `#cbe5ff`、深色 `#0074e8`；助手气泡浅色 `#e9eaeb`、深色 `#1f1f20`（`--hatch-agent-bubble-bg`；旧令牌 `--chat-agent-bubble` 为 `#fff`/`#252628`，DOM 实际不取它）。用户气泡最大宽 78%（触屏）/ 86%，助手侧同量级。
- 输入框（应用内）：胶囊 `rounded-32`，毛玻璃 `bg #ffffffc2 + backdrop-blur 36px`，阴影 elevation-1，内边距 `px-3 py-3`，正文 `15px/24px`，左右圆形按钮 `size-8`。
- 字体：Web端 `ui-sans-serif, system-ui, sans-serif`，无自定义字体文件；**Windows桌面版**通过 `data-hatch-windows-host` 启用本地 `Optimistic AI VF`（weight 400 600/400 italic）与 `Optimistic Mono VF`（300 800），回退 `system-ui`/`ui-monospace`；字重仍 400/500/600。
- 动效：常用 150/200/300ms；标准曲线 `cubic-bezier(.4,0,.2,1)`，进场 `(0,0,.2,1)`，强曲线 `cubic-bezier(.15,1,.4,1)`；视图切换 100ms；Windows桌面版全屏遮罩/quick-search scrim 固定150ms。**Dock系统导航图标是语义化线性Lottie微动效（6.33安装包静态反解：60fps约0.85–1.08s，进入整行/聚焦触发，播放中不打断、播完后再进入可重播，切页不自动重播；整图标不做scale弹跳，SVG近似按图标设计语义顺序，0.6–0.9s）**。
- Dock（桌面6.33）：78px宽、顶部72px留白不放Logo、中段垂直居中、底部工具区125px贴底且无横线；项高 `clamp(32px, calc((100dvh - 304px)/9), 56px)`、gap 10px，可视图标底44px圆；未激活透明，hover/聚焦/激活统一 `fill-secondary` 200ms、按下100ms；图标24px、主色 `.95→1`；设置项常态 `fill-secondary-elevated` 圆底；提示气泡右偏-4px、圆角8、12/16、`px-2 py-1.5`、毛玻璃blur60+三级阴影，0延迟、移过1.5s内即时切换。
- 聊天正文列 `max-w-3xl`（768px），右面板 `min-w-[312px]`，侧栏展开宽 280px，Dock 占位 Web 端 72px、**Windows桌面版 78px**。
- Windows桌面版：`html[data-hatch-windows-app]` 禁用移动端断点、强制所有 `md:` 桌面类生效，窗口缩到768px以下也不切手机布局；Dock顶部 `paddingTop=windowControlsTopInset`（原生注入，兜底 full-app 28px / thread 56px / 其他0），顶部槽72px=16px `pt-4`+56px 留白（常态不放Logo）；设置主面板 `min-w-[500px]` 改 `min-w-0`；聊天列最小默认宽480px；标题栏为WinUI `AppWindowTitleBar` 自绘（左图标+Muse，右系统最小化/最大化/关闭）。
- 移动端（<768px）：顶栏高60px、左右按钮36px圆钮；内容列 `px-4`（左右16）；底栏高52（加安全区），6个入口等分，图标盒28；输入胶囊高58、`rounded-32`、左右贴边12、底边在底栏上方66；左抽屉宽75%（上限384）、底部弹层 `rounded-t-24`、最高80/85dvh、拖拽把手48×4；弹层开500ms/关300ms（`ease-in-out`）。
- 移动端路由页：顶部32px占位 + 60px吸顶页头（标题34/40 600，滚动64px内缩到24px、背景层淡入）；右侧36px圆钮（svg21）。内容列 `max-w-[768px]`（资源库 `max-w-6xl`=1152），左右16；底部留白 `66px+safe`。动态条：图标40、标题18/26 500、正文16/22、动作栏高46；点子行：radius16、pad12、图标44、标题16/22 500、行尾24圆钮；目标行：radius12、pad 10/8、复选24（radius6）、追踪点6+光晕24（3.1s）、类别行高48；资源库卡片：squircle圆角19.9、预览16:10、信息条高65（图标44、标题13/18 600、副标12/16）、更多钮28。
- 移动端二级弹层：底部弹层统一 `rounded-t-24`、底 `#fcfcfc`、把手48×4；行式弹层（旁聊选项/消息菜单）行高46、radius12、pad 12/16、图标盒20、文字16/22；设置行高44、radius12、图标盒24（svg18）、chevron18（svg14）、右间距 `ps-7` 标题；下拉菜单浮层（对话操作）最小宽224、radius16、pad6、项高36、图标盒20（svg15）、文字14/20、弹簧曲线150ms；消息菜单顶部是28×28表情钮（20px字，hover scale1.25）。
- 深色（`.dark`，实测）：底 `#181819`、主字 `#fff`、次字 `rgba(242,247,255,.53)`、分隔 `#ffffff1f`；毛玻璃遮罩 `rgba(255,255,255,.06)`、下拉/输入胶囊 `rgba(56,56,56,.8)`；助手气泡 `#1f1f20`、用户气泡默认 `#0074e8`；36px 圆钮与表情「更多」钮底 `rgba(255,255,255,.12)`、把手 `#525456`；链接与「创建空间」按钮 `#1793ff`、成功绿 `#07b123`、危险红 `#fa4758`；邀请主按钮仍 `#0064d4`；资源库卡片底 `#181819`、描边白6%。尺寸/圆角/字级与浅色完全一致。
- 设置子页壳（同 sheet 横滑切换）：返回钮 28×28 圆底 + 标题 16/22 600（x52）；卡片外层 358 宽 `rounded-16 p-1.5` 底 `fill-secondary-elevated`，内行 346 宽 `rounded-12` 高 44/48/52/54；子页区块标题 14/20 600 次灰，行标题 14/20 400，副标 12/16 次灰。文件库图片网格 390 下 3 列、gap4（变量 `--hatch-media-grid-gap`，md 8）、tile 119.3×119.3 squircle；系统文件行 362×50 步长 51；空态标题 15/20 500 居中 y474。目标/动态/点子二级弹层与点子详情见 `mobile-routes.md` §12。

## 设计语言四条主线

1. **中性灰 + 单一蓝**。界面 95% 是灰阶（ai-gray 刻度 025→1100，冷调偏蓝），强调只给 `--hatch-accent` 蓝；成功绿 `#008200`、警告橙 `#c65323`、危险红 `#c01f37`（浅色）。
2. **大圆角、连续曲率**。卡片/气泡/输入框 16–32px，按钮和标签一律胶囊；气泡用 `corner-shape: superellipse(1)` 与 60% 角帽（短气泡不至于变椭圆）。
3. **面层靠 fill-* 而不是 border**。分区用 `fill-secondary`、`fill-secondary-elevated`（浅色是 5%/7.5%/10% 黑叠加）区分，分隔线是 10% 透明度的 `fill-divider`，浮层用毛玻璃 `fill-blur-thick` + 36px blur + elevation-1 阴影。
4. **克制的动效**。只动 opacity/scale/translate/背景色，时长短（100–300ms），按下有亮度反馈；大量 `motion-safe:`/`motion-reduce:` 保护。

## 落地到代码的步骤

1. 引入 `dist/muse-ai-ui.min.css`（单文件，含 tokens + kit + Windows 层；或按需分别引入 `assets/muse-tokens.css`、`assets/muse-kit.css`、`assets/muse-windows.css`；生产引用固定 tag，不用 `@main`；浅色默认，`class="dark"` 切深色；所有变量名与原站一一对应）；做Windows桌面壳再确保已引入 Windows 层，并在首帧渲染前给 `<html>` 加 `data-hatch-windows-app`、`data-hatch-windows-host`。需要改令牌数值时只改 `tokens/tokens.json`，运行 `python scripts/sync_tokens.py` 重新生成 CSS、中英文 README 核心表和 `references/tokens.md` 的生成表，再运行 `python scripts/build_dist.py` 刷新 `dist/`，最后用 `python scripts/sync_tokens.py --check`、`python scripts/build_dist.py --check` 确认无漂移。
2. 选布局：桌面应用 → `references/app-layout.md`；Windows桌面应用 → `references/app-layout.md` + `references/windows-app.md`；移动端应用 → `references/mobile.md`；单页/落地页 → `references/landing.md`。
3. 取组件规格：按 `references/components.md`（桌面）与 `references/mobile.md`（手机）的「类 → 数值」对照写成 CSS，或用 `assets/muse-kit.css` 现成类（`.muse-btn`、`.muse-bubble`、`.muse-composer`、`.muse-row`、`.muse-seg`、`.muse-dock`、`.muse-topbar`、`.muse-tabbar`、`.muse-composer-layer`、`.muse-sheet--left`、`.muse-sheet--bottom`、`.muse-listcell`…）；按钮默认单行，两行例外只用 `.muse-btn--wrap`，长文本/触屏命中区/屏幕阅读器文本可用 `.muse-truncate`、`.muse-clamp-2/4`、`.muse-hit-44`、`.muse-sr-only`。Web端用 `md`（≥768px）断点切换：宽处显示 Dock/侧栏/右面板，窄处显示顶栏/底栏/抽屉；**Windows桌面版不切移动布局**，用 `.muse-dock--windows`（78px）与标题栏留白变量。
4. 动效：只从 `references/motion.md` 的时长/曲线表里选；进场用 `(0,0,.2,1)`，状态切换用 `(.4,0,.2,1)`，面板/路由过渡用 `cubic-bezier(.15,1,.4,1)` 100–200ms；Windows桌面版全屏遮罩/quick-search scrim 用150ms。
5. 文案与溢出：按钮、标题、提示、报错、确认弹窗和空状态按 `references/content-rules.md`；按钮只写动作，默认单行，中文目标2–6字（硬上限8）、英文目标1–3词（硬上限4），禁止 `<br>`、自然折行和主 CTA 省略号截断。
6. 自动检查：运行 `python scripts/check_content_rules.py assets/ path/to/page.html`（Python 3.9+；退出码 0=通过、1=有 error、2=路径无效或无文件；`--json` 输出 schema 2.0），先清掉 error，再处理 warning；确需豁免时用同行 `<!-- muse-check-ignore: CODE | 理由 -->` / `/* muse-check-ignore: CODE | 理由 */`，不要往白名单加类名。
7. 交付前过一遍自检清单；改过令牌后运行 `python scripts/sync_tokens.py --check`，改过组件 CSS 或令牌后运行 `python scripts/build_dist.py --check`，改了脚本后运行 `python -m unittest discover -s tests -v`。
8. 可访问性与状态：按 `references/accessibility.md` 实现焦点陷阱、`aria-modal`、Esc 关闭与焦点归还、菜单 `aria-expanded`/方向键、聊天流 `role="log"` + `aria-busy` + 独立状态播报；按 `references/states.md` 补齐 loading/error/empty/长文案/RTL/减弱动效；不要在缺少令牌时自造数值。移动端上线前按 `references/mobile-device-checklist.md` 在 iOS Safari / Android Chrome 真机回填，未回填前不要把模拟结论写成真机实测。

## 自检清单

- [ ] 页面底色是 `#fcfcfc` 而不是纯白；卡片/气泡才是 `#fff`。
- [ ] 正文没有用 14px 以下；聊天正文 16/26（`text-response`）或输入区 15/24。
- [ ] 圆角落在 4 的倍数或 22/32 这几个站内值上，没有随手 6px/10px 混用（10 和 12 都有明确用途：任务行 10、会话行 12）。
- [ ] 按钮是 36 或 44 高，或 24/28/32/36 的圆钮；悬停是亮度变化，不是换色。
- [ ] 按钮文案默认单行、无 `<br>` 或自然折行；中文≤6字（硬上限8）、英文≤3词（硬上限4）；放不下时先缩文案或把说明移出按钮。
- [ ] 主 CTA 未被省略号截断；两行例外只加 `.muse-btn--wrap` 并用 `min-height` + 上下内边距，不固定高度硬裁。
- [ ] 仅图标按钮都有可访问名称（`aria-label` 或能解析到非空文本的 `aria-labelledby`，不再接受 `title` 兜底）；触屏命中区≥44×44px；`img` 有 `alt`。
- [ ] 弹层 `role="dialog" aria-modal="true"` + `aria-labelledby`；打开焦点进入、Tab 循环、背景 `inert`、Esc 关闭、关闭后焦点归还触发器（嵌套逐层归还）；菜单触发器 `aria-expanded`/`aria-haspopup`，`↑/↓/Home/End/Enter/Esc` 可用。
- [ ] 聊天流 `role="log"`；流式回复只加 `aria-busy`，用单独 `.muse-sr-only` 状态节点播报「生成中/完成」，不逐 token 刷屏；错误用 `role="alert"` 或状态节点且只播报一次。
- [ ] 每个组件补齐 default / hover / active / focus-visible / disabled；表单、列表、弹层、聊天补 loading / error / empty（见 `references/states.md`）；状态不能只靠颜色表达。
- [ ] 长文案/中英混排/URL/代码块不撑破容器；产品支持 RTL 时用逻辑属性并镜像方向图标；减弱动效下没有位移、缩放、连续脉动或自动播放的 Lottie。
- [ ] 对比度：正文/关键控件达 WCAG 2.2 AA；三级/四级文字只做占位或非关键辅助；深色主按钮白字缺口按 `references/accessibility.md` §6 处理（改深色前景或压深背景），不要忽略。
- [ ] 移动端真机（iOS Safari / Android Chrome）按 `references/mobile-device-checklist.md` 验收并回填；未测项不得写成真机通过；iOS 可聚焦输入字号≥16px。
- [ ] 已运行 `python scripts/check_content_rules.py assets/ <页面>` 且退出码为 0（无 error；路径写错会返回 2，不能当成通过）。
- [ ] 改动过 `tokens/tokens.json` 时，已运行 `python scripts/sync_tokens.py` 且 `python scripts/sync_tokens.py --check` 退出码为 0。
- [ ] 改动过令牌或 `assets/muse-kit.css` / `assets/muse-windows.css` 时，已运行 `python scripts/build_dist.py` 且 `python scripts/build_dist.py --check` 退出码为 0。
- [ ] 气泡圆角 22px 且带角帽；用户气泡右对齐、助手气泡左对齐无头像。
- [ ] 文本色只用 primary/secondary/tertiary 三级，没有自造灰。
- [ ] 每个 transition 都是 150/200/300ms 之一，且带 `prefers-reduced-motion` 兜底。
- [ ] 图标是线性 16–20px（stroke 风格），与 14px/20px 行高文字居中对齐。
- [ ] 移动端（<768px）没有 Dock/侧栏/右面板，而是汉堡+头像芯片+邀请的60px顶栏、6格底栏（高52）、输入胶囊底边留66；所有贴底元素都加 `env(safe-area-inset-bottom)`。
- [ ] 移动端抽屉/弹层用的是 `translateX(-100%)` / `translateY(100%)` 进出（开500ms、关300ms，`ease-in-out`），并为 `prefers-reduced-motion` 关闭动画。
- [ ] 移动端路由页有 32px 顶占位 + 60px 吸顶页头，标题 34/40；内容左右 16、底部留 66px；行尾「更多」是 24（点子/目标）或 28（资源库）的透明圆钮，不是带底色的 36px 圆钮。
- [ ] 移动端资源库卡片是 squircle 圆角（16px 基准，支持 `corner-shape` 时 19.9px）+ 1px 边框 + 16:10 预览 + 65px 信息条，不是普通 12px 圆角卡片。
- [ ] 二级弹层只有底部弹层（圆角顶24）和锚定下拉菜单（radius16、最小宽224）两种；行式操作统一 46px 高、radius12、图标盒20，设置列表行是 44px 高、图标盒24；危险项（删除）文字 `#c01f37` 而不是整行红底。
- [ ] 深色下没有残留浅色写死值：页面/弹层/卡片底是 `#181819` 而不是 `#fcfcfc` 或纯黑；圆钮底走 `--fill-secondary-elevated`（`rgba(255,255,255,.12)`）；危险项走 `--text-destructive`（深色 `#fa4758`）；资源库卡片描边深色是白6%；遮罩深色 `rgba(255,255,255,.06)`；切换只在 `<html>` 加 `.dark`，组件尺寸不变。
- [ ] Windows桌面版首帧前已加 `data-hatch-windows-app` 与 `data-hatch-windows-host`；窗口缩到768px以下仍保持桌面Dock+三栏，没有切出手机底栏/Sheet。
- [ ] Windows桌面版Dock宽78px、头像槽高72px；Dock顶部留白读 `windowControlsTopInset`（原生值，兜底全应用28px/独立会话56px），没有写死成所有窗口通用值。
- [ ] Windows桌面版字体为 `Optimistic AI VF` / `Optimistic Mono VF` 并带回退；设置主面板 `min-width:0`；全屏遮罩/quick-search scrim 150ms；首帧主题跟随系统 `prefers-color-scheme`，支持 system/light/dark 三态并监听系统变化；应用内切换与系统变化都通过原生桥接同步标题栏和 Mica/窗口背景，固定明暗偏好不被系统主题回调刷回；窗口首帧背景色与解析主题一致。

## 明确的边界

- 本库是样式规范，不包含业务逻辑、图标字形文件、字体文件；图标按线性风格自备。非 Meta 官方项目；不重新分发字体、图标源文件、Lottie 源文件、Logo 或品牌素材，详见 `NOTICE.md`、`assets/NOTICE.md`。
- `references/content-rules.md` 是为 AI 生成补充的项目约束（默认走按钮单行路线，两行只走 `.muse-btn--wrap`），不是 muse.ai 原站文案的实测记录；原站按钮样本仍以抓取/实测文档为准。
- 站内 `--spacing-density`（.875/1/1.125）与 `--radius-density`（.5/1/1.2）是「紧凑/默认/宽松」三档主题，默认 1；复刻时不需要实现，除非要做密度切换。
- 数值来自令牌与类名矩阵（移动端另加390×844设备模拟下的元素量测），非真机、非逐像素截图；若与原站差 1–2px，以原站截图为准并回写本文件。
- 移动端覆盖主聊天、旁聊抽屉、更多弹层、状态弹层、动态/点子/目标/文件库四个路由页，以及邀请、设置（根页 + 11 个二级子页）、旁聊选项、对话操作菜单、消息菜单、空间下拉/空间选项、目标头部/行选项、动态版块编辑、动态单元选项、点子更多菜单、点子详情、文件库全部视图与空间详情；仍需注意的边界只有设置「退出」确认弹层（避免登出未点）、权限选择/连接器授权等更深一层浮层与 hover/active 瞬时态，清单见 `mobile-routes.md` §14。
- 手机原生 App 不在范围；所有移动端数值来自 Chromium 390×844 设备模拟，不是 iOS 真机。真机清单与待填记录见 `references/mobile-device-checklist.md`，iOS Safari / Android Chrome 当前均为“未测”，回填后再升级覆盖率与证据等级。
- 可访问性：原站 CSS/DOM 可见的焦点样式、ARIA、Radix 用法为 B 级；焦点陷阱、Esc、焦点归还、`aria-live`、键盘顺序、对比度边界与状态补齐写入 `references/accessibility.md`、`references/states.md`，属于 P 级规范或对标核验，运行时尚未自动化验证。按 sRGB 相对亮度手算，浅色三级/四级文字、深色三级文字与深色主按钮白字（约3.16:1）不达 WCAG 2.2 AA 正文4.5:1；处理方案见 `references/accessibility.md` §6。
- Windows桌面版数值来自2026-12-16本机安装的 `Facebook.Muse 6.22.0.0` MSIX包静态基线，以及2026-12-19对 `Facebook.Muse_6.33.100.0` 安装包的关键差异静态复核（复核项见 `references/windows-app.md` §13）；不是登录态逐屏截图，也不是6.33全量重测；原生WinUI登录/引导/错误恢复页不在Web Hatch令牌体系内。包内 Optimistic 字体文件不随仓库分发，复刻时需自备或使用系统字体回退。详见 `references/windows-app.md` §12。
- 主题覆盖：浅色全量实测；深色已覆盖主聊天/四路由页/首批弹层，并在 2026-12-16 用真 Chrome `.dark` 复测设置子页（通用/浏览器/连接器）、更多/设置根页、文件库空间视图与菜单、空间详情、目标头部/行选项、动态编辑/单元选项、点子更多菜单/详情等关键二级界面；结论是尺寸全同、只有表面色变化，数值见 `mobile-routes.md` §9/§13、`app-layout.md` §8、`tokens.md` §3，`assets/muse-tokens.css` 的 `.dark` 块与实测一致。其余未逐页复测的二级界面按同一套语义令牌推导。Windows桌面版核心色令牌与Web一致，首帧读系统深浅色，原生 `setTheme()` 可再覆盖。深色数据是在真实页面强制给 `<html>` 加 `.dark` 量测，不等同于设置菜单切换、持久化与系统主题监听路径；逐项覆盖率与未测项见 `references/coverage.md`。

## 仓库与许可

- 仓库：`https://github.com/saul-dsh/muse-ai-ui`，完整目录说明与安装方式见 `README.md`。
- 文档、CSS 与示例代码采用 MIT License（见 `LICENSE`）。
- 非 Meta 官方项目；muse.ai 的名称、标识与界面设计相关权利归其权利人所有，仅用于学习、兼容实现与设计参考。
# 应用外壳布局（登录后的主界面）

> **证据等级**：A+B（Web 桌面为 2026-12-15/16 登录态 DOM/计算样式，组件尺寸与类名来自原站样式分包）+ C（Windows 6.22 基线/6.33 关键差异复核，仅静态源码）。深色只复测关键界面，未逐页复测的深色与瞬时态为 D；键盘焦点/减弱动效未逐页实测。详见 [`evidence.md`](evidence.md)、[`coverage.md`](coverage.md)。

骨架来自登录态实际 DOM：`div[data-slot=sidebar-wrapper] > [data-slot=flexbox] > 三栏 + Dock`。整页 `h-dvh w-dvw overflow-hidden`，滚动发生在各自的面板内部，不是 window。

> Windows 桌面版差异（6.33.100.0 安装包复核）：Dock宽 **78px**（下图与下文默认值为Web端72px），顶部 `paddingTop=windowControlsTopInset`（原生标题栏注入，兜底 full-app 28px / thread 56px / 其他0），顶部槽高72px=16px `pt-4` + 56px 内容，常规桌面下为空留白、**不放Logo**（仅在旁聊侧栏固定且聊天折叠等特定状态才放入口）；设置主面板 `min-w-[500px]` 改 `min-w-0`。详见 `windows-app.md` 与 `assets/muse-windows.css`。

```
┌────┬──────────────┬────────────────────────────┬──────────────────┐
│Dock│ 会话侧栏(可折叠) │        聊天列（居中 768）        │  右面板(≥312)     │
│72px│   280px       │  顶部：邀请按钮 / 形象头          │  形象+名字+状态     │
│    │ 搜索胶囊 h-36  │  聊天流 role=log（max-w-3xl）    │  分段控件 4 tab    │
│    │ 会话行 h-36    │  日期分隔                        │  预定任务列表      │
│    │ rounded-12    │  消息气泡（用户右、助手左）         │  昨天/更早 分组    │
│    │              │  底部：浮动输入胶囊 rounded-32     │                  │
└────┴──────────────┴────────────────────────────┴──────────────────┘
```

## 1. Dock（最左竖向图标栏，6.33.100.0 桌面版源码复核）

| 项 | 规格 |
| --- | --- |
| 容器 | `div[data-hatch-dock]` `absolute start-0 top-0 bottom-0 hidden md:flex flex-col z-[26]`；`--hatch-shell-nav-inset` Windows桌面版 78px。外栏透明，右缘一条 `w-px` `bg-fill-divider`；外侧 `transition-shadow duration-200`，仅打开溢出菜单时切 `shadow-blur-elevation-03 bg-bg-primary`。 |
| 纵向结构 | 顶部固定槽 `h-[72px]`（常态空白，不放Logo）；中段 `flex-1 overflow-y-auto scrollbar-hide` 内层 `my-auto` 垂直居中；底部工具区 `relative z-10 min-h-[125px] pb-1 mt-auto`，**无横向分隔线**，设置按钮贴底（距底4px）。 |
| 响应式项高 | 桌面项高 `clamp(32px, calc(100/9 dvh - 304/9px), 56px)`（约 `(100dvh - 304px) / 9`，900px高时=56px，650px时≈38.4px），上下 `padding-block:5px`（`itemGap/2`，gap=10px），行间无额外 gap；**不是固定48px**。 |
| 可视图标底 | `44×44 rounded-full`（`size=56 > 40` 时 `min(44,size)`）；未激活**透明**，hover / focus-visible / 激活统一 `bg-fill-secondary`（不是 elevated）；`transition:background-color,opacity 200ms`，按下态 `transition-duration:100ms`，**无缩放、无弹跳**。 |
| 图标 | 静态/海报态字号 24px（`itemSize>40 ? 24 : round(2/3*itemSize)`）；Lottie 画框 32px；颜色 `text-text-primary`（不是 secondary），`.dock-system-icon` 默认 `opacity:.95`，hover / 激活 / 按下到 `1`。 |
| 设置按钮 | 底部工具区唯一贴底项：整行可点、内层 44px 圆；常态就有底 `bg-fill-secondary-elevated`（深色 `bg-fill-primary`），hover `bg-fill-secondary`；图标本身是两横线菜单图标（不是独立主题切换钮）。 |
| 系统图标动画 | 系统导航（Chat/Search/Feed/Ideas/Goals/Library/Connections）是内容语义化 Lottie 微动效（聊天气泡轻摆+三点依次弹出、搜索镜圈描出、目标打勾、资源库四形状描出、点子灯泡摇摆、连接双人晃动），60fps 约51–65帧=0.85–1.08s；`l2r`：pointerenter（在整行）或 focus 触发，播放中忽略重复触发，`onComplete` 停末帧并复位，离开后再进入可从头重播；切页不自动重播。 |
| 分组 | 系统区（聊天、搜索）→ 功能/空间图标（动态、点子、目标、资源库、连接、Agent）→ 分隔线 `h-px w-7 bg-fill-divider` → 空间图标（各自彩图，hover `scale(1.15)` 150ms ease-out）→「创建空间」＋按钮；无未读角标时不显示，音频播放时当前来源底部才出现 4 条强调色波形。 |
| 空间图标 | `.space-icon.space-icon-no-shadow`（opacity .9，hover `filter: brightness(1.1)`，active `brightness(1.2)` 100ms），img `h-[90%] w-[90%] object-contain`。 |
| 出现动效 | `[data-hatch-dock-rail][data-reveal-active=true] .hatch-dock-reveal-item { animation: .18s ease-out both hatch-dock-icon-reveal }`（`opacity 0 + translateX(-12px)` → 原位），逐项延迟 `index*30ms`；底部设置项延迟 330ms；`prefers-reduced-motion` 关闭；只在首次挂载/首开跑一次，不随路由重播。 |
| 提示气泡 | 每个 Dock 项包 Radix Tooltip：Provider `delayDuration:0`、`skipDelayDuration:1500`；content `side="right" sideOffset={-4}`，`rounded-8`，`text-caption-1`（12/16），`px-2 py-1.5`，`bg-fill-blur-thick` + `backdrop-blur-elevation-03`（blur 60px）+ `shadow-blur-elevation-03`，`text-text-primary`；内容 `gap-2` 放标签与快捷键（快捷键 `text-text-secondary`）；进场 `fade-in-0 zoom-in-95 slide-in-from-left-2`（150ms），无序文延迟。 |

## 2. 会话侧栏（“旁聊”面板）

| 项 | 规格 |
| --- | --- |
| 宽度 | `w-[280px]`，`border-s border-separator`，`transition-[width] duration-200 ease-in-out`（折叠时 `w-0` + `overflow-hidden`） |
| 顶部搜索 | `px-3`；输入胶囊 `h-9 rounded-full border border-separator bg-fill-blur-thick shadow-blur-elevation-050 ps-2.5 pe-4 gap-1.5`，内 `<input>` 用 `text-subheadline-medium`，占位/文本色 `text-text-primary`；右侧 `size-6` 圆钮（旁聊选项） |
| 滚动区 | `px-3 pb-3`，`overflow-y-auto overscroll-y-contain`，自绘滚动条（轨道 16px，滑块 12px 含 4px padding，`rounded-4`，`bg-(--scroll-thumb)`，默认透明、悬停容器才显形，300ms 淡入 / 悬停瞬间显示） |
| 会话行 | `h-9 w-full rounded-12 px-2 gap-0.5 flex items-center text-subheadline`；文字 `px-1`，右侧时间 `text-caption-1 text-text-secondary me-1` 仅 hover 显示；hover 底 `bg-fill-secondary-elevated/50`；选中行（主聊天）常驻 `bg-fill-secondary-elevated/50` |
| 分组标题 | 行高 `h-9 rounded-full px-2.5`，文字 `text-subheadline-medium text-text-secondary`；旁边 `size-6 rounded-full` 加号按钮，默认 `md:invisible`，分组 hover 才显示 |
| 行尾操作 | `size-6` 圆钮（更多对话操作），仅 hover 显示，`ms-[3px]` |
| 折叠分组 | `grid` + `grid-template-rows` 过渡 200ms（`motion-safe:`），行间 `gap-px`，整列 `px-3` 容器 |
| 拖拽调宽 | 右缘 `w-4` 透明把手，`cursor-e-resize`；本体 `w-px bg-fill-divider`，hover 时换成竖向渐变 `var(--panel-resize-divider-focused-gradient)` |

## 3. 聊天列（中间）

| 项 | 规格 |
| --- | --- |
| 容器 | `relative flex min-h-0 min-w-0 flex-1 flex-col overflow-hidden`；内部滚动区 `role=region aria-label=聊天对话`，`overflow-y-auto overscroll-y-contain` |
| 内容宽 | 消息列与输入框都 `mx-auto w-full max-w-3xl`（768px）；左右内边距 `px-[var(--hatch-chat-thread-inline-padding,1.5rem)]`（桌面 24px / 紧凑 16px） |
| 流方向 | `flex-col-reverse`，`pb-8 pt-18`（底部 32 / 顶部 72），`@container/chat-feed`（用容器查询定气泡宽度） |
| 顶部渐隐 | `pointer-events-none absolute inset-x-0 top-0 z-10 h-44`（176px，两层渐隐 `h-44` + `-z-10 h-28`），让顶栏文字浮在聊天内容上方 |
| 右上角按钮 | 「邀请」：位于 `absolute end-3 top-0 h-15 flex items-center` 内；胶囊 `h-9 px-3.5 rounded-full text-subheadline-medium gap-0.5 text-text-primary shadow-blur-elevation-01 backdrop-blur-elevation-01` |
| 顶部形象头 | `mx-auto max-w-3xl px-2 pt-2`；列宽 `w-28`，头像 `size-14 rounded-full`，名牌 `rounded-18 px-2.5 pt-1.5 pb-1.5 -mt-1 text-footnote-medium`；滚动后收成悬浮头像（见下） |
| 日期分隔 | `py-4 text-center`，文字 `text-caption-1 text-text-secondary`（如“12月15日 22:41”“8:32”） |
| 消息间隙 | 每条消息组 `flex flex-col gap-2`；同组连续消息用 `.hatch-chat-groupable-bubble` 合并圆角 |
| 底部悬浮形象 | 滚动后头像以 `fixed` 悬浮在输入框上方：`fixed z-[20] px-4`，内容 `mx-auto w-full max-w-3xl`，`transition-transform duration-200 ease-[cubic-bezier(.4,0,.2,1)]`，`motion-reduce:transition-none` |

## 4. 输入区（浮动在聊天列底部）

| 项 | 规格 |
| --- | --- |
| 定位 | `pointer-events-none fixed z-[20] ... px-4 pb-[env(keyboard-inset-height,0px)]`，内层 `mx-auto w-full max-w-3xl pointer-events-auto` |
| 胶囊本体 | `rounded-32 border border-transparent bg-fill-blur-thick backdrop-blur-elevation-01(36px) shadow-blur-elevation-01 cursor-text flex flex-col`；内边距 `px-3 py-3` |
| 文本行 | `relative flex min-h-8 min-w-0 items-center ps-10 pe-20`（左让 40 给附件钮，右让 80 给发送/语音） |
| 占位符 | 绝对定位同高，`text-[15px] leading-[24px] text-text-tertiary`，文案“消息” |
| 输入 | `<textarea>` `text-[15px] leading-[24px] text-text-primary max-h-48(192px) h-6 min-h-6 resize-none bg-transparent p-0`，`field-sizing-fixed`，超出滚动 |
| 附件钮 | `absolute start-3 bottom-3`，`size-8 rounded-full`，hover `bg-fill-secondary-elevated`，`transition-colors`；图标线性 16–18px |
| 右侧按钮组 | `absolute end-3 bottom-3 flex items-center`；语音输入 / 发送均 `size-8 rounded-full`，同一网格位置切换（`grid place-items-center`），间距 `ps-1` |

## 5. 右面板（形象 + 状态 + 任务）

| 项 | 规格 |
| --- | --- |
| 容器 | 外层 `relative z-10 flex shrink-0 items-stretch`，内层 `min-w-[312px] border-s border-fill-divider flex flex-col overflow-hidden`；左缘 `w-4 -ms-2` 拖拽把手（`cursor-e-resize`） |
| 关闭按钮 | `absolute end-3 top-0 z-10`，`size-9 rounded-full text-text-secondary hover:bg-fill-secondary-elevated` |
| 形象区 | `flex flex-col items-center px-4 pb-11`；列宽 `w-64`（256px）；头像为圆形视频（`aspect-square rounded-full overflow-hidden`，内描边 1px `#0000001a`）；右下角编辑钮 `size-8 rounded-full bg-fill-secondary`（悬停/按下用 brightness 1.15/0.9 深色，.975/.965 浅色） |
| 名字/状态 | 名字 `text-title-2-medium text-text-primary`（22/28 500）；状态 `text-body-status text-text-secondary gap-1`（17/22），前置 `text-text-success` 小圆点（“已连接”） |
| 分段控件（动态/批准/身份/邮箱） | 外框 `flex-1 rounded-full bg-fill-secondary p-1 gap-x-3 gap-y-3`；滑块 `absolute inset-y-1 rounded-16 bg-fill-primary-elevated shadow-blur-elevation-01`；每个 tab `size-7 p-1.5 rounded-16 flex-auto`（28px 方钮，圆角 16）；tab 间竖分隔 `w-px h-4 rounded-1 bg-fill-divider transition-opacity`（激活侧的分隔线 `opacity-0`） |
| 面板滚动区 | `overflow-y-auto`，底部 `pb-3`；每个 section `px-4 pb-4` |
| 分组头 | `<h3 class="text-body-medium pt-2">`，行为 `button py-1 -my-1 flex justify-between gap-2 w-full`，右侧 chevron，hover `brightness-95`；外层 `flex flex-col gap-2` 可折叠 |
| 任务/活动行 | `flex w-full items-start gap-2 py-2 rounded-10 px-2 hover:bg-fill-secondary`；缩略图 `size-10 rounded-10`（无图时 `bg-fill-secondary rounded-10` 放图标）；标题 `text-subheadline-medium`；第二行 `text-footnote text-text-secondary`（其中时间/主信息可用 `text-text-primary`）；第三行 `text-caption-1 text-text-secondary tabular-nums`（频率“每6小时/每日”） |
| “查看所有预定任务” | `w-full h-9 rounded-full px-3.5 text-subheadline-medium gap-0.5 hover:bg-fill-secondary-elevated` |
| 底部收尾 | `flex items-center justify-center py-4` |

## 6. z-index 与层叠

| 层 | z |
| --- | --- |
| Dock 栏 | 26 |
| 聊天顶部渐隐、右面板关闭钮、面板内 tab | 10 |
| 输入区、悬浮形象、滚动条 thumb/track、拖拽把手 | 20 |
| 普通内容 / 面板 | 0 |

## 7. 响应式与容器查询（移动端细则见 `mobile.md`）

- 断点：`sm 640 / md 768 / lg 1024`（`rem` 基准 16px）。`md`（≥768px）是桌面/移动的分水岭：Dock 是 `hidden md:flex`，底部标签栏是 `md:hidden`。
- Windows 桌面版例外：`html[data-hatch-windows-app]` 存在时移动端检测的媒体查询变成 `not all`，所有 `md:` 工具类被 `:where([data-hatch-windows-app] *)` 无条件复制生效，因此窗口缩到768px以下也不走本条移动端布局。
- `<768px`（已实测）：不再有三栏，改为「60px 顶栏（汉堡36圆钮＋112×88头像芯片＋邀请36圆钮）＋全宽聊天流（`px-4`，内容宽=视口−32）＋底部悬浮输入胶囊（`rounded-32`、`px-3 py-3`、高58、左右贴边12、底边留66）＋52px 底部标签栏（6等分、图标盒28）」；旁聊侧栏变成宽75%（上限384px）的左抽屉，右面板变成可拖拽的底部弹层（`rounded-t-24`、最高85dvh）。详见 `mobile.md`。
- `touch:` 变体：触屏设备上消息旁的操作栏改为常驻（`touch:static touch:scale-100 touch:opacity-100 touch:mb-0`），旁聊行的时间与「···」、气泡最大宽退回 78%；消息「更多」按钮 `size-7` 弹出的是底部弹层而非桌面 popover。
- `@container/chat-feed`：气泡最大宽用容器宽度算 `min(calc(78% + 1rem), calc(100cqw - 2.75rem))`，右侧留 44px 操作栏位；移动端实测：用户气泡上限78%、助手气泡上限86%（助手气泡 `w-full`）。
- 四个路由页（动态/点子/目标/文件库）不走进聊天列：各自有独立滚动容器 + `sticky top-0` 的 60px 页头（上方 32px 占位），内容列仍居中（`max-w-[768px]`，文件库 `max-w-6xl`），底部留 `66px+safe` 给底栏；页头标题随滚动 64px 内从 34px 缩到 24px、背景层淡入。容器查询 `@library-wide/library-shell` 控制文件库的宽版头部（窄屏标题变下拉按钮）。详见 `mobile-routes.md` §1–§5。

## 8. 深浅色切换

- 根节点加 `.dark`（或 `.dark-elevated`：底从 `#181819` 抬到 `#28292b`）即整套语义变量切换；`[data-accent-color=monochrome]` 把强调色换成黑白（主按钮黑底白字 / 深色下白底黑字）。
- 站点还提供 `[data-style=default|dense|airy]` 两档密度：`--spacing-density` .875/1/1.125、`--radius-density` .5/1/1.2；默认 `default`。
- 桌面端深色实测（2026-12-16，1440×900 登录态快照加 `.dark` 重渲染）：页面底 `#181819`；左侧 240px 会话侧栏、中间聊天列、右侧 360px 面板底均为 `#181819`，面板左缘 1px 分隔 `#ffffff1f`；最左 72px Dock 轨道在深色下有一个 `dark:bg-[var(--ai-gray-900)]` 的底层面（`#383b3d`）；助手气泡 `rgb(31,31,32)` = `#1f1f20`（`--hatch-agent-bubble-bg`），文字 `#fff`；底部输入框 `rounded-32` 毛玻璃底 `rgba(56,56,56,.8)`（`--fill-blur-thick` 深色值），文字白；`--shadow-elevation-1/3` 深色数值不变；`--hatch-primary-action-background` 深色 `#1793ff`。布局尺寸与浅色完全相同。
# 应用外壳布局（登录后的主界面）

骨架来自登录态实际 DOM：`div[data-slot=sidebar-wrapper] > [data-slot=flexbox] > 三栏 + Dock`。整页 `h-dvh w-dvw overflow-hidden`，滚动发生在各自的面板内部，不是 window。

> Windows 桌面版差异（6.22.0.0）：Dock宽 **78px**（下图与下文默认值为Web端72px），顶部 `paddingTop=windowControlsTopInset`（原生标题栏注入，兜底 full-app 28px / thread 56px / 其他0），头像槽高72px含`pt-4`；`html[data-hatch-windows-app]` 会禁用 `<768px` 移动端检测并强制所有 `md:` 类生效，窗口再窄也不切成手机布局；设置主面板 `min-w-[500px]` 改 `min-w-0`。详见 `windows-app.md` 与 `assets/muse-windows.css`。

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

## 1. Dock（最左竖向图标栏）

| 项 | 规格 |
| --- | --- |
| 容器 | `absolute start-0 top-0 bottom-0 hidden md:flex flex-col z-[26]`，内容区左让位 `md:ms-[var(--hatch-shell-nav-inset,72px)]`（Web默认72px；Windows桌面版为78px，见 `windows-app.md`） |
| 纵向排布 | 上：`pt-4` 固定区（聊天图标）；中：`flex-1 overflow-y-auto scrollbar-hide`，内容 `my-auto` 垂直居中；下：`pb-1`（下载应用、设置） |
| 项 | 整宽点击区，图标居中；系统图标底 `rounded-full bg-fill-secondary`（`dock-system-icon`，默认 opacity .95，hover/选中 1） |
| 分组 | 系统区（聊天、搜索）→ 功能图标（动态、点子、目标、资源库）→ 分隔线 `h-px w-7 bg-fill-divider` → 空间图标（各自彩图，hover `scale(1.15)` 150ms ease-out）→ 「创建空间」＋按钮 |
| 空间图标 | `.space-icon.space-icon-no-shadow`（opacity .9，hover `filter: brightness(1.1)`，active `brightness(1.2)` 100ms），img `h-[90%] w-[90%] object-contain` |
| 出现动效 | `[data-hatch-dock-rail][data-reveal-active=true] .hatch-dock-reveal-item { animation: .18s ease-out both hatch-dock-icon-reveal }`（`opacity 0 + translateX(-12px)` → 原位），`prefers-reduced-motion` 时关闭 |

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
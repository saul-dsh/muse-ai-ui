# 移动端 mobile（<768px 的 Web 应用界面）

> **证据等级**：A+B（2026-12-16 Chromium 390×844 设备模拟 + 无头 Chrome 量测；不是 iOS/Android 真机）+ D（安全区/软键盘换算、未逐页复测的深色界面）。深色关键界面为真 Chrome 强制 `.dark` 复测；焦点/减弱动效运行时未逐页验证。见 [`evidence.md`](evidence.md)、[`coverage.md`](coverage.md)。

数据来源：2026-12-16 用本机 Chrome 登录态进入 muse.ai，DevTools 设备模拟 390×844、dpr 2、触屏、iPhone UA，分别抓取：主聊天、旁聊左抽屉、更多底部弹层、状态底部弹层 4 份渲染 DOM；再把主聊天 DOM 放进无头 Chrome（390×844、触屏）量 `getBoundingClientRect` 与计算样式。同日又抓了动态/点子/目标/文件库 4 个路由页与 5 个二级弹层/菜单，见 `mobile-routes.md`。标「实测」的是量出来的，标「类名」的是 Tailwind 类换算（4px 基数）。账号自定义聊天皮肤不纳入规范，气泡配色记录站点默认令牌。

## 1. 断点与视口

- 移动布局 = `<768px`（`md` 以下）。Dock 是 `hidden md:flex`，底栏是 `md:hidden`，二者互斥。
- `<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=2, viewport-fit=cover, interactive-widget=resizes-content">`；`theme-color` 浅色 `#fcfcfc`、深色 `#17171a`。
- 根尺寸用 `h-dvh w-dvw`；四周安全区一律 `env(safe-area-inset-left/right/bottom)`；键盘高度 `env(keyboard-inset-height, 0px)`。
- 触屏变体 `touch:`（hover 不可用）：时间戳、行尾「···」、消息操作栏都从 hover 显现改为常驻；用户气泡最大宽 78%。

## 2. 外壳结构

```
根        flex h-dvh w-dvw overflow-hidden
壳层      mx-[max(env(safe-area-inset-left),env(safe-area-inset-right))]（桌面才加 md:ms-[72px]）
├ 侧栏    移动端 w-0 收起，transition-[width] 200ms ease-in-out；由左抽屉代替
├ 主列    flex-1 min-w-0 flex-col：顶部渐隐 + 顶栏 + 聊天滚动区 + 输入层
└ 底栏    nav[aria-label=主导航]，md:hidden
```

桌面专属的 Dock、常驻侧栏、右面板在移动端全部不出现；对应入口改为：汉堡→旁聊抽屉，头像芯片→状态底部弹层，底栏「更多」→菜单底部弹层。

## 3. 顶部栏（浮在聊天流上方，总高60px）

| 项 | 规格（实测@390） |
| --- | --- |
| 渐隐遮罩 | 父层 `pointer-events-none absolute inset-x-0 top-0 z-10 h-44`（176px），内层渐变 `-z-10 h-28`（112px）从 `bg-bg-primary` 渐到透明，保证滚动内容在顶栏后淡出 |
| 顶栏行 | `absolute start-3 top-0 flex h-[60px] items-center gap-2`；左右贴边 12px |
| 左·汉堡圆钮 | 36×36，`size-9 rounded-full`，底 `bg-fill-blur-thick`（`#ffffffc2`），阴影 `shadow-blur-elevation-01`，**无** backdrop-blur；图标20px、`text-text-secondary`；`data-slot="sheet-trigger"`，打开左抽屉「旁聊」 |
| 中·头像芯片 | 列宽112（`w-28`）、`min-h-[88px]`，水平居中（x=139）；头像圆56×56（`size-14 rounded-full`）；名字条 `-mt-1 rounded-18 px-2.5 py-1.5 text-footnote-medium`（13/18、500）。整块是按钮，打开「状态」底部弹层 |
| 右·邀请圆钮 | 36×36，x=342（end-3）；`size-9 rounded-full bg-fill-blur-thick shadow-blur-elevation-01 backdrop-blur-elevation-01`；图标20px；打开「邀请」底部弹层 |

## 4. 聊天流

| 项 | 规格（实测@390） |
| --- | --- |
| 滚动区 | 390×752；底部留白 `pb-8`（32px）再加输入层预留；`overscroll-y-contain` |
| 列容器 | `mx-auto w-full max-w-3xl px-4` → 内容宽358（390−32）；`@container/chat-feed`；消息组 `flex flex-col gap-2`（8px） |
| 日期分隔 | `py-4 text-center text-caption-1 text-text-secondary`（12/16，行高实测15） |
| 助手气泡 | `w-full min-h-[44px] px-[15px] py-[11px] rounded-22`；最大宽86%（实测307.9=358×0.86）；正文16/22；底色 `--hatch-agent-bubble-bg` |
| 用户气泡 | 右对齐 `ms-auto w-fit max-w-full`；`min-h-[44px] px-[15px] py-[11px] rounded-22`；文字16/22 `whitespace-pre-wrap`；最大宽78%（358×0.78≈279） |
| 角帽 | 与桌面一致：`rounded-22` 编译成四角 `min(22px, 60%)`，`corner-shape: superellipse(1)` |
| 消息操作栏 | 触屏常驻：`touch:static touch:opacity-100 touch:scale-100 touch:mb-0 touch:mt-1`；「更多选项」是28×28圆钮（`size-7`），点击弹**底部弹层**而不是桌面 popover |
| 建议回复 | `w-full rounded-10 border border-dashed border-text-quaternary px-2.5 py-2 flex items-center gap-2 text-[15px] leading-[24px]` |

## 5. 输入胶囊（fixed，浮在底栏之上）

| 项 | 规格（实测@390） |
| --- | --- |
| 定位层 | `pointer-events-none fixed z-[20] flex flex-col items-center px-[calc(max(safe-left,safe-right)+var(--spacing-3))]`；底部 `pb-[max(calc(max(var(--hatch-tab-bar-height,66px),12px)+env(safe-area-inset-bottom)),calc(env(keyboard-inset-height,0px)+12px))]`。实测：左右12、`padding-bottom:66px`，层高124（胶囊58+66） |
| 胶囊 | 宽366（100%）、高58；`rounded-32`、`border 1px transparent`、`bg-fill-blur-thick`、`backdrop-blur 36px`、阴影 `elevation-1`、`px-3 py-3`（12px） |
| 文字行 | `relative flex min-h-8 min-w-0 items-center ps-10 pe-20` → 实测340×32，左让40、右让80 |
| 输入框 | `<textarea>` 15/24px，起始高24，`max-h-48`（192px）；占位符「消息」`text-text-tertiary` 15/24 |
| 附件钮 | 32×32，`absolute start-3 bottom-3`（相对胶囊x=12,y=12），透明底、hover `fill-secondary-elevated`；图标18px |
| 语音/发送钮 | 32×32，`absolute end-3 bottom-3`；与桌面同一套 32px 圆钮 |
| 键盘弹起 | 定位层底部改用 `keyboard-inset-height + 12px`，配合 `interactive-widget=resizes-content` 压缩视口 |

## 6. 底部标签栏（移动端独有）

- `<nav aria-label="主导航">`：`absolute inset-x-0 bottom-0 z-10 flex items-center justify-around md:hidden bg-bg-primary shadow-blur-elevation-01 pb-[env(safe-area-inset-bottom,0px)]`。
- 实测@390：高52（y=792..844）；6个入口等分（每格65px、`flex-1`），每项 `py-3`（上下12）＋图标盒28×28（`inline-flex items-center justify-center`，字形约21px）。
- 顺序：聊天（`<a>`）、动态（`<a>`）、点子（`<a>`）、目标（`<a>`）、文件库（`<a>`）、更多（`<button>`，开菜单弹层）。无文字标签，只有 `aria-label`。
- 激活项 `text-icon-primary`，未激活 `text-icon-secondary`。
- 高度变量 `--hatch-tab-bar-height`：JS 在桌面写 `0px`，移动端留空回退到66px（比实际52多14px余量，就是胶囊与底栏之间那道缝）；输入层和页面滚动区底部留白都按这个变量算，底栏高度改了要同步改它。
- 路由页（动态/点子/目标/文件库）底部留白：`pb-[calc(var(--hatch-tab-bar-height,66px)+env(safe-area-inset-bottom,0px))] md:pb-0`。

## 7. 左抽屉（旁聊）与底部弹层

两者都是 Radix Sheet，`data-slot="sheet-overlay"` 遮罩 `fixed inset-0 z-50 bg-fill-blur-ultrathin`，进出场 `animate-in fade-in-0` / `fade-out-0`（默认150ms）。内容 `z-50`，带 `shadow-blur-elevation-03`、`skeleton-surface-elevated`，支持 `motion-reduce:animate-none`。

| | 左抽屉（旁聊） | 底部弹层（更多 / 状态） |
| --- | --- | --- |
| 类名要点 | `fixed inset-y-0 left-[env(safe-area-inset-left,0px)] h-full w-3/4 sm:max-w-sm bg-bg-primary flex-col p-0` | `fixed inset-x-[max(safe-left,safe-right)] bottom-[env(keyboard-inset-height,0px)] h-auto rounded-t-24 bg-bg-primary flex-col max-h-[85dvh]`（更多用 `85vh`）`pb-8`（状态用 `pb-[calc(safe-bottom+32px)]`） |
| 宽度/尺寸 | 视口75%（390→292.5），上限384（`sm:max-w-sm`） | 满宽；最高85dvh |
| 进场 | `slide-in-from-left`：translateX(−100%)→0，`duration-500 ease-in-out` | `slide-in-from-bottom`：translateY(100%)→0，`duration-500 ease-in-out` |
| 退场 | `slide-out-to-left`，`duration-300` | `slide-out-to-bottom`，`duration-300` |
| 拖拽把手 | 无 | `pt-3 pb-1` 居中，条 `h-1 w-12 rounded-full bg-fill-tertiary`（48×4） |
| 标题 | `h2` 视觉隐藏（sr-only），可访问名「旁聊」 | sr-only，可访问名「更多」/「状态」 |

**左抽屉内容**：顶部60px工具条（`px-3`）：搜索胶囊 `h-9 rounded-full bg-fill-blur-thick shadow-blur-elevation-050 border border-separator ps-2.5 pe-4 gap-1.5`（放大镜18px）＋右侧「旁聊选项」24px圆钮。列表 `px-3 pb-3`、`gap-px`：

- 会话行（`data-testid="hatch-thread-row"`）：`h-9 rounded-12 px-2 gap-0.5`，选中行 `bg-fill-secondary-elevated/50 pe-1`；文字 `text-subheadline`（14/20）；时间 `text-caption-1`（12/16）触屏常显；行尾「更多对话操作」24px圆钮（`touch:flex`，无圆角 hover）。
- 分组头「旁聊」：`h-9 rounded-full px-2.5`，文字 `text-subheadline-medium text-text-secondary`，chevron 24px盒、图标20px；右侧「新旁聊」加号24px圆钮；分组展开 `grid-template-rows 1fr` 过渡200ms。

**底部弹层内容**（更多）：`flex-1 overflow-y-auto px-4 pt-2 pb-4`。分组标题 `text-footnote-emphasized text-text-secondary px-3 pt-3 pb-1`。列表单元（`data-slot="list-cell"`）：`min-h-[44px] rounded-12 px-3 py-2 flex items-center`，左侧图标盒 `me-2 size-7`（图标24px），文字 `text-body-medium`（16/22），当前项 `text-[var(--hatch-accent)]`；行尾「更多选项」44×44（`size-11`）圆钮（触屏热区，图标20px）。分组：标签页（聊天/动态/点子/目标/文件库）→ 空间（各空间＋创建空间）→ 分隔线 `h-px mx-3 my-3 bg-fill-divider` → 报告问题 → 设置。

**状态弹层**：顶部 `px-4 pb-2` 放分段控件（与右面板同规格：外框 `rounded-full p-1 bg-fill-secondary`，滑块 `rounded-16 bg-fill-primary-elevated shadow-blur-elevation-01`，每项 `size-7 p-1.5 flex-auto`，分隔 `w-px h-4 bg-fill-divider`），四个图标 tab：动态/批准/身份/邮箱。下方可滚动：折叠区 `px-4 pb-4`，「10项预定任务」`h3 text-body-medium pt-2`＋chevron 20px，任务行 `w-full items-start gap-2 py-2 rounded-10 px-2 hover:bg-fill-secondary`，标题 `text-subheadline-medium`、时间 `text-footnote text-text-secondary`（重点时间 `text-text-primary`）、频率 `text-caption-1 tabular-nums`；「查看所有预定任务」`h-9 w-full rounded-full px-3.5 text-subheadline-medium`；「昨天」活动行带40×40 `rounded-10 bg-fill-secondary` 图标缩略图。

**二级弹层（邀请 / 设置 / 旁聊选项 / 对话操作菜单 / 消息菜单）** 沿用同一套底部弹层骨架：把手 48×4、标题 sr-only、`max-h` 80vh 或 85vh；区别在于加载列表、表情行、下拉菜单或刮刮卡等内部结构，详见 `mobile-routes.md` §6。

## 8. 尺寸速查（390×844、无刘海、无安全区）

| 元素 | 数值 |
| --- | --- |
| 顶部渐隐 / 渐变层 | 176 / 112 |
| 顶栏高 / 左右贴边 | 60 / 12 |
| 汉堡、邀请圆钮 | 36×36（y=12） |
| 头像列 / 头像圆 | 112×88 / 56×56 |
| 名字条字体 | 13/18，500 |
| 聊天内容宽 / 气泡 pad | 358（px-4）/ 11×15 |
| 助手气泡上限 / 用户气泡上限 | 86% / 78% |
| 气泡圆角 / 最小高 | `min(22px,60%)` / 44 |
| 消息「更多」钮 | 28×28 |
| 输入层左右 / 底部留白 | 12 / 66 |
| 胶囊 | 366×58，圆角32，blur 36 |
| 文字行内边距 | 左40、右80 |
| textarea | 15/24，最大高192 |
| 附件、语音钮 | 32×32 |
| 底部标签栏 | 高52，6格各65，图标盒28 |
| 左抽屉宽 | 75%（上限384） |
| 底部弹层 | 圆角顶24，最高80/85vh，把手48×4 |
| 弹层列表项 / 行尾钮 | 最小高44 / 44×44 |
| 路由页头 | 顶占位32 + 页头60，标题34/40→24（滚64px），右钮36 |
| 资源库卡片 | 圆角19.9（squircle上限），预览16:10，信息条高65 |

## 9. 安全区、软键盘与真机验证

### 9.1 Chromium 模拟结论与换算（A/B + D）

- 有 Home Indicator 的 iPhone：底栏高 = 52 + 34 = 86px；输入层底部留白 = 66 + 34 = 100px；底部弹层额外加 `env(safe-area-inset-bottom)`。这是基于安全区34px的换算，不是真机量测。
- 刘海/灵动岛横屏时左右 `env(safe-area-inset-left/right)` 会由壳层、输入层、抽屉、底部弹层的 `inset`/`padding` 自动吸收。
- 本页数值来自 Chromium 设备模拟，不是 iOS Safari / Android Chrome 真机实测；`dvh`、`env()`、软键盘 `interactive-widget` 的真实行为以真机为准（Android Chrome 支持 `resizes-content`，iOS Safari 靠 `keyboard-inset-height` 兜底但支持度有限）。

### 9.2 真机验证结果（待测）

截至 2026-12-19：**iOS Safari 真机未测，Android Chrome 真机未测**。真机与模拟分栏记录、执行步骤、iOS 输入框≥16px 防缩放处理与回填规则见 [`mobile-device-checklist.md`](mobile-device-checklist.md)。在回填前，相关结论保持 D 级，不写成真机实测。

## 10. 未覆盖范围

- 动态、点子、目标、文件库四个路由页与邀请/设置/旁聊选项/对话操作菜单/消息菜单，以及设置 11 个二级子页、文件库全部视图与空间详情、空间菜单、目标/动态/点子二级弹层：已抓取并量测，见 `mobile-routes.md` §1–§14；仅设置「退出」确认弹层、连接器授权等更深一层流程与部分瞬时态未点开，见该文件 §14。
- 深色主题：主聊天、抽屉、四个路由页、首批弹层与关键二级界面（设置子页、文件库空间视图、空间详情、目标/动态选项、点子菜单与详情等）均已用真 Chrome `.dark` 实测（2026-12-16），主聊天深色数值见 `mobile-routes.md` §9.4，二级界面见 §13。
- 手机原生 App（如有）不在本库范围，本库只覆盖 Web 界面。
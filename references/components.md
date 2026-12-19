# 组件规格（类名 → 数值）

> **证据等级**：A+B（原站真实类名串 + 登录态渲染计算值，浅色为主；深色差异来自 2026-12-16 关键界面复测）+ C（§8 Windows 6.22 基线/6.33 关键差异静态复核）。未逐页复测的状态、平台差异及其他补充规则属于 D/P；逐项状态见 [`coverage.md`](coverage.md)，分级定义见 [`evidence.md`](evidence.md)。各组件的 loading / error / empty / 长文案 / RTL / 减弱动效补齐规则见 [`states.md`](states.md)，焦点与可访问性硬约束见 [`accessibility.md`](accessibility.md)。

所有「配方」都是原站真实类名串的翻译；`h-9`=36px、`size-8`=32px、`rounded-16`=16px（见 `tokens.md` §5/§6）。浅色为默认，括号里是深色差异。

## 1. 按钮

> 文案与溢出硬规则：按钮标签默认单行，禁止自然折行和 `<br>`；中文目标 2–6 字（硬上限 8）、英文目标 1–3 词（硬上限 4）；放不下先缩文案或把说明移出按钮。完整规则见 `content-rules.md`，只有显式加 `.muse-btn--wrap` 的例外场景才允许两行。

### 1.1 胶囊按钮（主/次）

基础串：`inline-flex shrink-0 cursor-pointer select-none items-center justify-center gap-0.5 rounded-full focus:not-focus-visible:outline-none disabled:cursor-not-allowed disabled:opacity-50`

| 变体 | 高 | 左右内边距 | 字 | 底 / 字色 | 悬停 / 按下 | 用例 |
| --- | --- | --- | --- | --- | --- | --- |
| 主按钮·中 | `h-9` 36px | `px-4` 16px | `text-subheadline-medium` 14/20 500 | `bg-hatch-primary-action-background`（浅 `#0064d4` / 深 `#4b93ff`），字 `#fff`（深色下 `#111112`） | `hover:brightness-95` → `active:brightness-90`（深色 `hover:brightness-110` → `active:brightness-95`） | 落地页右上「Log in」 |
| 主按钮·大 | `h-11` 44px | `px-3.5` 14px | `text-body-medium` 16/22 500 | `bg-hatch-accent` `#0064d4`，字 `text-text-white` | `hover:brightness-95` → `active:brightness-90` | 登录面板「Continue」（`w-full`、`mt-5`、`disabled:opacity-30`） |
| 次按钮·浮层 | `h-9` 36px | `px-3.5` 14px | `text-subheadline-medium` | 透明底 + `shadow-blur-elevation-01` + `backdrop-blur-elevation-01`（36px），字 `text-text-primary` | app 内用 `hover:brightness(.99)` → `active:brightness(.975)`（深色 `.90`） | 聊天区右上「邀请」 |
| 次按钮·通栏 | `h-9` 36px，`w-full` | `px-3.5` | `text-subheadline-medium` | 透明，`hover:bg-fill-secondary-elevated`，`active:brightness(.965)` | — | 右面板「查看所有预定任务」 |
| 次按钮·纯悬停 | `h-9` 36px | `px-3.5` | `text-subheadline-medium` | 透明，`hover:bg-fill-secondary-elevated` | — | 通用 |

规律：**所有胶囊按钮都是 `rounded-full` + 14px/500 字（大按钮 16px/500）+ 36 或 44 高；状态反馈一律用 `filter: brightness()` 或 5%–7.5% 的 `fill-secondary(-elevated)`，没有描边按钮变体。**

### 1.2 圆图标按钮

基础串：`inline-flex shrink-0 cursor-pointer items-center justify-center rounded-full transition-transform duration-150 ease-in-out select-none disabled:cursor-not-allowed disabled:opacity-50`，内含一层 `m-0.5` 的图标容器（图标与按钮同心，四周留 2px）。

| 尺寸 | 类 | 用例 | 底 / 状态 |
| --- | --- | --- | --- |
| 24px | `size-6` | 侧栏「新旁聊」「更多对话操作」「旁聊选项」；关闭标签 | 透明；`hover:enabled:bg-fill-secondary`，`text-text-secondary`；`active → brightness(.965)`（深色 .9） |
| 28px | `size-7 p-1.5`（分段控件内 tab，`rounded-16`） | 右面板 4 个 tab | 透明；激活由滑块表现 |
| 32px | `size-8` | 输入框附件 / 语音 / 发送；右面板形象编辑钮 | 透明 + `hover:enabled:bg-fill-secondary-elevated`；`transition-colors`；编辑钮为 `bg-fill-secondary` + brightness 反馈（浅 .975/.965，深 1.15/.9） |
| 36px | `size-9` | 右面板「关闭面板」 | 透明 + `hover:bg-fill-secondary-elevated`，`text-text-secondary` |
| 40px | `size-10` | 仅作为任务缩略图占位（非按钮） | `rounded-10` |

### 1.3 其它点击态

- 空间图标（Dock 内彩图）：`transition-transform duration-150 ease-out`，hover `scale(1.15)`；图片自身 `.space-icon` opacity .9 → hover 1 且 `brightness(1.1)`。
- 列表行 / 任务行 hover：`bg-fill-secondary` 或 `bg-fill-secondary-elevated/50`。
- 折叠标题 hover：`brightness-95`（深色 `brightness-110`）。
- 定位：焦点态用 `outline`（颜色 `--fill-outline` `#1793ff`），并统一 `focus:not-focus-visible:outline-none`（仅键盘焦点显示）。

## 2. 输入框

| 场景 | 规格 |
| --- | --- |
| 应用输入胶囊 | 见 `app-layout.md` §4：`rounded-32`、`border border-transparent`、`bg-fill-blur-thick`、`backdrop-blur 36px`、`shadow-elevation-1`、`px-3 py-3`；文本 `15px/24px`；占位符 `text-text-tertiary`；最大高 `max-h-48`（192px） |
| 侧栏搜索 | 容器 `h-9 rounded-full border border-separator bg-fill-blur-thick shadow-blur-elevation-050(无阴影) gap-1.5 ps-2.5 pe-4`；图标 `text-text-secondary`；input `text-subheadline-medium`（14/20 500）`bg-transparent outline-none`；聚焦时 `focus-within:outline`（`outline-offset-0`） |
| 落地页登录输入 | `h-[54px] w-full px-4 rounded-20 py-2.5 text-body(16/22) bg-fill-secondary-elevated text-text-primary placeholder:text-text-secondary`；`focus-visible:outline`、`-outline-offset-1`；上方 label `text-subheadline text-text-secondary mb-1 px-2`，下方说明 `text-caption-1 text-text-secondary mt-2 px-1.5` |
| 禁用 | `disabled:opacity-50 disabled:pointer-events-none` |

## 3. 聊天气泡

| 项 | 规格 |
| --- | --- |
| 气泡本体 | `hatch-chat-groupable-bubble rounded-22 min-h-[44px] px-[15px] py-[11px] relative z-[1] break-words max-w-full` |
| 圆角实现 | `border-*-radius: min(var(--radius), var(--hatch-chat-bubble-corner-cap, 60%))` 双写（兼容 `corner-shape`），并用 `corner-shape: superellipse(1)`；四角变量 `--hatch-chat-bubble-radius-start-start/-start-end/-end-start/-end-end`，默认 22px，**尾角 6px**（`--hatch-chat-bubble-scale-base: 22px`、`--hatch-chat-bubble-scale-tuck: 6px`，实测单条用户消息为 22/22/6/22）。`min(…, 60%)` 保证小气泡不变椭圆 |
| 用户气泡 | `ms-auto`（右对齐）、`bg-chat-user-bubble`（浅 `#cbe5ff` / 深 `#0074e8`）、`text-chat-user-text`（= `text-text-primary`，浅色下黑字）；外层 `w-fit flex-col items-end` |
| 助手气泡 | 左对齐、无头像、`w-full`、`bg-[var(--hatch-agent-bubble-bg)]`（浅 `#e9eaeb` / 深 `#1f1f20`，即 `ai-gray-100/1050`）、正文字号 `16/22`（正文 `prose` 强制 `!text-[16px] !leading-[22px]`，段落 `my-0`，列表 `my-0 mb-1`，图片 `max-h-[200px] cursor-pointer`） |
| 宽度上限 | 用户：`max-w-[min(calc(78% + 1rem), calc(100cqw - 2.75rem))]`，触屏退回 `78%`；助手：同公式，比例 `86%`。`2.75rem`=44px 是右侧操作栏预留位 |
| 引用上下文气泡 | `hatch-chat-reply-context-bubble(-user/-agent)`：`bg-[var(--hatch-agent-bubble-bg)] px-4 py-2 pb-6 mb-[-16px] max-w-[520px] rounded-22`（尾角 6px）；文字 `text-[13px] leading-[20px] text-text-secondary line-clamp-1` |
| 消息上方小标 | `text-caption-2 text-text-secondary mb-1.5 gap-1 self-end me-4`（如“你回复了 {助手名}”，前置 12px 线性回复图标；占位符按账号实际名称替换） |
| 消息操作栏 | 绝对定位在消息侧：`absolute inset-y-0 my-auto h-fit flex shrink-0 gap-?`；默认 `opacity-0 scale-95`，`transition-[opacity,scale]`；`group-hover/msg` 或 `focus-within` 或菜单打开时 `opacity-100 scale-100`；触屏常驻。栏宽占位 `2.75rem`（44px），内含 `size-6/7` 圆图标钮（复制、赞/踩、重试、更多） |
| 日期分隔 | `py-4 text-center` + `text-caption-1 text-text-secondary` |
| 消息间距 | 相邻消息组 `gap-2`（8px）；同一组内嵌套 `.hatch-chat-groupable-bubble .hatch-chat-groupable-bubble` 仍 22px，由外层 `gap-2` 分隔 |

## 4. 分段控件（右面板 4 个 tab）

- 轨道：`relative flex flex-1 items-center rounded-full bg-fill-secondary p-1`（内部留 4px 内边距）
- 滑块：`absolute inset-y-1 rounded-16 bg-fill-primary-elevated shadow-blur-elevation-01`，宽度 = 激活 tab 宽度
- tab：`relative z-10 flex flex-auto items-center justify-center rounded-16 size-7 p-1.5 -outline-offset-2 select-none`，图标 16px，文字/图标色 `text-text-primary`（未选中 `text-text-secondary`）
- tab 间分隔线：`w-px h-4 rounded-1 bg-fill-divider self-center transition-opacity`，被激活 tab 相邻的那条 `opacity-0`
- 切换动画：滑块位移（`left/width` 过渡，标准曲线）

## 5. 列表行

| 类型 | 配方 |
| --- | --- |
| 会话行（侧栏） | `group relative flex h-9 w-full items-center gap-0.5 rounded-12 px-2 text-start`；文本 `px-1` + `text-subheadline truncate`；时间 `text-caption-1 text-text-secondary me-1`（hover 才显示）；hover `bg-fill-secondary-elevated/50`；选中常驻该底色 |
| 分组标题行 | `h-9 rounded-full px-2.5 gap-1`；文字 `text-subheadline-medium text-text-secondary`；加号 `size-6 rounded-full` 默认隐藏（`md:invisible`），组 hover 显形 |
| 任务 / 活动行 | `flex w-full items-start gap-2 rounded-10 px-2 py-2 text-start hover:bg-fill-secondary`；缩略图 `size-10 rounded-10`（占位 `bg-fill-secondary`）；主标题 `text-subheadline-medium text-text-primary break-words`；副标题 `text-footnote text-text-secondary`；第三行 `text-caption-1 text-text-secondary tabular-nums`；行间 `gap-px`，行外再套 `-mx-2` 抵消 section 的 `px-4` |
| 列表分组头 | `<h3 class="text-body-medium text-text-primary pt-2">`，触发器 `-my-1 flex w-full items-center justify-between gap-2 py-1`，右侧 chevron `text-text-primary` |

## 6. 浮层、徽标与细节

- 浮签 / 名牌：`rounded-18 px-2.5 pt-1.5 pb-1.5`，`bg-white`（深色 `#28292b`），`shadow-blur-elevation-01`，文字 `text-footnote-medium`。
- 毛玻璃浮层统一配方：`bg-fill-blur-thick` + `backdrop-filter: blur(36px)` + `box-shadow: var(--shadow-elevation-1)`。
- 状态点：`size-?`（6–8px 圆点）`bg-current text-text-success`；状态文字 `text-body-status text-text-secondary`。
- 分割线：横向 `h-px bg-fill-divider`；Dock 分组线 `h-px w-7`；面板边界 `border-s border-fill-divider`（1px）。
- 滚动条（自绘，覆盖原生）：轨道宽 16px 透明；滑块 12px 宽、内缩 4px、`rounded-4`、色 `--scroll-thumb`；默认 `opacity-0`，容器 hover 或内部聚焦时显形（`transition-opacity duration-300`，hover 时 0 延迟）；聊天区 `hatch-chat-scrollbar` 同样处理。
- 骨架屏：`animate-pulse-light bg-fill-primary rounded-full`（如 32px 圆形头像占位）。
- 键盘焦点：`outline` 2px，颜色 `--fill-outline`；组件多写 `focus:not-focus-visible:outline-none` 保证鼠标点击不出框。

## 7. 常见错误写法（与原站不符）

- ❌ 给按钮加 1px 边框或渐变；原站只有纯色胶囊 + brightness 反馈。
- ❌ 助手气泡用白色卡片 + 阴影；应用内助手气泡是 `#e9eaeb` 灰块，无阴影无描边。
- ❌ 气泡统一 16px 或 24px 圆角；原站是 22px + 6px 尾角 + 60% 上限。
- ❌ 输入框用直角或 12px 圆角；原站是 32px 全胶囊 + 毛玻璃。
- ❌ 弹窗/面板用纯白；原站浮层是 `fill-blur-thick` 毛玻璃。
- ❌ 用 accent 蓝做大面积背景；蓝色只出现在主按钮、链接、焦点、选中指示。
- ❌ 按钮里塞解释性长句任其折成两行，或用 `<br>` 手动换行；默认单行，例外只用 `.muse-btn--wrap`。
- ❌ 主 CTA 用省略号截断文案，或用固定高度 + `overflow: hidden` 把两行字裁掉；放不下先缩文案或把说明移出按钮。
- ❌ 仅图标按钮没有 `aria-label`；视觉尺寸保持 24/28/32/36px，但触屏命中区需扩到至少 44×44px（可用 `.muse-hit-44`）。

## 8. Windows 桌面版补充

- 按钮、输入框、气泡、分段控件与列表行尺寸沿用上表，没有单独的Windows组件刻度。
- Windows桌面版差异集中在壳层与设置弹窗：Dock因标题栏留白改用78px（`assets/muse-windows.css` 的 `.muse-dock--windows`）；设置主内容区 `min-w-[500px]` 在Windows下改为 `min-w-0`；设置关闭钮为28px高圆钮；通用页“开机运行”开关为 `h-5 w-9 rounded-full`（20×36px）。完整说明见 `windows-app.md`。
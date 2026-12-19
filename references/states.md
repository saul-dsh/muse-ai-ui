# 组件状态矩阵（默认 / 交互 / 异常 / 国际化）

> **证据等级**：B（原站源码/渲染 DOM 可见的默认、hover、active、focus-visible、disabled 等状态规则）+ P（原站未逐页实测或未明确的 loading、error、empty、长文案、中英混排、RTL、减弱动效补齐约束）。矩阵中的 `B` 不代表运行时已逐项验证，`P` 不是 muse.ai 原站行为；见 [`evidence.md`](evidence.md)、[`accessibility.md`](accessibility.md)、[`coverage.md`](coverage.md)。

## 1. 读表方式

- **B**：原站类名/样式规则里可见，按原值复刻（详见 `components.md`、`motion.md`）。
- **P**：本项目要求补齐的状态与验收约束；原站没有采集到的状态不得写成“Muse 实测”，按 P 实现。
- **—**：该组件不适用或本次未覆盖。
- 列顺序：默认 / Hover / Active（pressed）/ Focus-visible / Disabled / Loading / Error / Empty / 长文案·中英混排 / RTL / 减弱动效。

## 2. 总矩阵

| 组件组 | 默认 | Hover | Active | Focus | Disabled | Loading | Error | Empty | 长文案 / 混排 | RTL | 减弱动效 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 胶囊按钮（主/次） | B | B | B | B | B | P | P | — | P + `content-rules` | P | P |
| 图标圆钮 | B | B | B | B | B | P | — | — | — | P | P |
| 输入框 / 聊天输入胶囊 | B | B | B | B | B | P | P | P | P | P | P |
| 聊天气泡 | B | B | B | P | — | P | P | P | P | P | P |
| 分段控件 | B | B | B | B | P | P | — | — | P | P | P |
| 列表行 / 任务行 | B | B | B | B | P | P | P | P | P | P | P |
| Dock 项 | B | B | B | B | P | — | — | — | P | P | P |
| 底部弹层 / 对话框 | B | — | — | P | — | P | P | P | P | P | P |
| 菜单 / 下拉项 | B | B | B | B | P | P | P | P | P | P | P |
| 设置行 / 开关 | B | B | B | P | P | P | P | — | P | P | P |
| 资源库卡片 | B | B | B | B | P | P | P | P | P | P | P |
| 提示条 / Toast / 错误条 | P | P | P | P | — | P | P | — | P | P | P |

## 3. 各组补齐规则

### 3.1 胶囊按钮（`.muse-btn` / `--primary` / `--lg` / `--block`）

- **默认**：高36或44px、`rounded-full`；主按钮浅色 `#0064d4` 白字，次按钮透明/毛玻璃；`type="button"`（表单提交除外）。
- **Hover / Active**：hover `brightness(.95)`，active `brightness(.90/.965)`，不改背景令牌；不做位移/缩放弹跳。
- **Focus-visible**：2px `--fill-outline` 外框，offset 2px；鼠标点击不出现焦点框（`focus:not-focus-visible:outline-none` 或 `:focus-visible` 规则）。
- **Disabled**：`opacity:.5`（大按钮/登录提交可 `.3`）、`cursor:not-allowed`、`pointer-events:none`，同时用原生 `disabled` 或 `aria-disabled="true"`；不要只把文字变灰。
- **Loading（P）**：保持原宽度不变（`min-width` 锁定），左侧放16px进度图标或旋转，文字可换成「处理中」，`aria-busy="true"` 且禁止重复提交；旋转在 `prefers-reduced-motion` 下改静态状态或文字，不无限动。
- **Error（P）**：按钮本身不做红底；错误归表单字段/`role="alert"` 提示，提交按钮恢复可用并可重试；危险操作按钮沿用危险色而非错误态。
- **长文案 / 混排**：遵守 `content-rules.md`：默认单行，中文2–6字（硬上限8）、英文1–3词（硬上限4）；不写 `<br>`，两行只用 `.muse-btn--wrap` + `min-height`；中英混排不因英文单词撑破圆角（`min-width:auto; max-width:100%`）。

### 3.2 图标圆钮（`.muse-iconbtn`）

- **默认/交互**：视觉24/28/32/36px，触屏用 `.muse-hit-44` 扩到44×44；hover 底 `--fill-secondary`，active 亮度变化；图标24px线性为主。
- **Focus/Disabled**：同按钮；必须有可访问名（`aria-label` 或非空 `aria-labelledby`），装饰性 SVG `aria-hidden="true"`。
- **Loading（P）**：图标替换为进度指示并保留原 `aria-label` 说明当前动作，完成后恢复；不要移除按钮导致布局跳动。
- **RTL**：仅方向性图标（返回、chevron、发送箭头）按 `dir` 镜像；品牌/语义图标不镜像。

### 3.3 输入框 / 聊天输入胶囊（`.muse-input` / `.muse-composer`）

- **默认**：圆角32px胶囊（应用内）或20px（落地页），毛玻璃/叠加面；正文15/24（落地页16/22），占位符用次灰；必须有关联 label。
- **Hover / Focus**：hover 用现有底色/边框反馈；键盘焦点 outline `--fill-outline` 2px，内容不因 outline 被裁切（`outline-offset` 0–2px）。
- **Disabled（P）**：`opacity:.5` + `cursor:not-allowed`，原生 `disabled`；不可复制/提交，保持可读 label。
- **Loading（P）**：发送按钮可显示进度/禁用，输入框可保持可编辑或 `aria-busy` 标明处理中；不要清空用户输入直到成功。
- **Error（P）**：`aria-invalid="true"` + `aria-describedby="err-id"`，下方错误文案 `--text-destructive` 12/16或13/18；不要只靠红色边框；错误出现后焦点可回到字段但不要抢输入。
- **Empty**：占位符给出动作提示，不写整句解释；`textarea` 高度自适应，空态不发空请求。
- **长文案 / 混排 / RTL**：多行 `overflow-wrap:anywhere`；输入方向跟随 `dir`，占位符 `text-align:start`；代码/URL不撑破容器。
- **iOS 真机（P）**：可聚焦输入在 iOS Safari 的字号≥16px，防止聚焦自动放大页面（见 [`mobile-device-checklist.md`](mobile-device-checklist.md)）。

### 3.4 聊天气泡

- **默认**：四角22px + `min(22px,60%)` 角帽；用户右对齐（浅色 `#cbe5ff`/深色 `#0074e8`），助手左对齐（浅色 `#e9eaeb`/深色 `#1f1f20`），无头像。
- **Hover / Focus**：消息操作栏桌面 hover/focus-within 显现，触屏 `touch:` 常驻；操作按钮可聚焦并有可访问名；气泡正文不可作为唯一焦点目标（除非可操作）。
- **Loading（P）**：等待回复用三点/骨架 `aria-hidden="true"` + `.muse-sr-only` 状态文本；`prefers-reduced-motion` 下停止跳动；流式生成加 `aria-busy="true"`，完成后移除。
- **Error（P）**：失败消息在气泡下方显示错误说明 + 「重试」按钮；`role="alert"` 只播报一次；重试中禁用重复点击。
- **Empty**：主聊天空态给简短标题、2–3条可点击建议，建议按钮遵守文案硬规则。
- **长文案 / 混排**：中文/英文/URL/code 都需换行；`overflow-wrap:anywhere; min-width:0`；代码块横向滚动不撑破气泡；超长消息折叠时用 `.muse-clamp-4` + 展开按钮。
- **RTL**：用户/助手左右对齐逻辑翻转（user → inline-start 或按产品定义保持一致的对齐语义），角帽方向同步；数字/URL 仍按 bidi 正确显示。

### 3.5 分段控件（右面板4 tab / 页面分段）

- **默认**：容器圆角、滑块用 `--fill-primary-elevated` 或按原站；`role="tablist"` / `button[role="tab"]`（或按钮组 + `aria-pressed`）。
- **Hover / Active / Focus**：hover 次级底；active 按下亮度；focus-visible outline；选中态用 `aria-selected="true"` 或 `aria-pressed="true"`，不能只靠底色。
- **Disabled（P）**：`disabled` + `opacity:.5`，不响应点击/键盘；**Loading（P）**：保留4个 tab 的宽度，内容区骨架，tab 仍可切换或明确禁用。
- **长文案**：tab 标签控制2–4字，长标签用 tooltip/aria-label 补全并允许截断（`min-width:0`）；RTL 顺序逻辑翻转，滑块动画在减弱动效下即时跳转。

### 3.6 列表行 / 任务行（侧栏会话、目标行、设置行、文件行）

- **默认**：按原站高度（36/44/46/48/50/52/54px 等）与圆角（10/12/16px）；整行可点用原生 `button` 或 `role="button" tabindex="0"` + Enter/Space。
- **Hover / Active / Focus**：hover `--fill-secondary` 或 `--fill-secondary-elevated`；active pressed；focus-visible 外框或内描边（确保不被 `overflow:hidden` 裁掉）；行尾操作按钮单独可聚焦，不嵌套可点击按钮/链接。
- **Disabled / Loading / Error / Empty（P）**：禁用项 `aria-disabled` + `opacity:.5`；加载显示3–5条骨架行；加载失败在列表内显示错误 + 重试；空列表显示空态标题 + 创建/筛选动作，不显示空白表格。
- **长文案 / 混排**：单行标题 `--muse-truncate` + `min-width:0`，副标可 `.muse-clamp-2`；提供完整文本的 `title`/tooltip 或详情页；中英数字混排不撑破行尾按钮。
- **RTL**：chevron/时间戳位置翻转，使用 padding-inline/margin-inline；文本 start 对齐。

### 3.7 Dock 项

- **默认**：78px（Windows）或72px（Web）轨道；图标底44px圆，未激活透明，hover/focus-visible/激活 `--fill-secondary` 200ms，按下100ms；图标24px；当前页 `aria-current="page"`。
- **Focus**：键盘焦点可见（`--fill-outline` 或与激活底同步高亮）；Tooltip 通过 `aria-describedby` 关联，不抢焦点。
- **Disabled（P）**：不可用入口禁用并说明原因（tooltip/aria-disabled），不要只隐藏图标。
- **减弱动效**：关闭逐项入场动画（`animation:none`）、Lottie 不自动播放显示静态终帧、不缩放弹跳；Tooltip 延迟不影响键盘可达。
- **RTL**：Dock 固定在界面 start 侧还是保持左侧需按产品约定统一；不要只手翻图标而布局不翻。

### 3.8 底部弹层 / 对话框

- **默认**：`role="dialog" aria-modal="true"` + 标题；移动端底部弹层 `rounded-t-24`、把手48×4、最高80/85dvh；桌面弹窗按原站圆角阴影。
- **开合**：开500ms/关300ms（`ease-in-out`）；减弱动效下直接终态；遮罩可点击关闭时必须有键盘 Esc 等价路径。
- **焦点（P）**：打开焦点入层、Tab 循环、背景 `inert`、Esc 关闭、关闭后焦点归还触发器；嵌套弹层逐层归还。
- **Loading / Error / Empty（P）**：内容区加载用骨架/进度 + `.muse-sr-only` 文本；加载失败在层内显示错误和「重试」，不要直接静默关闭；列表为空显示空态与单一动作；底部固定操作按钮不被内容滚动盖住。
- **长文案 / 滚动**：内部 `overflow-y:auto; overscroll-behavior:contain`，长文本换行；按钮遵守单行规则；RTL 抽屉侧边/把手方向逻辑翻转。

### 3.9 菜单 / 下拉项

- **默认/触发**：trigger `aria-haspopup` + `aria-expanded`；菜单 `role="menu"`，项 `role="menuitem"`，最小宽224px；项高36（桌面下拉）或46（底部菜单）。
- **Hover / Active / Focus**：hover/焦点底 `--fill-secondary-elevated`，危险项 `--text-destructive`；键盘 `↑/↓/Home/End/Enter/Esc`，Esc 关闭并归还焦点。
- **Disabled / Loading（P）**：禁用项 `aria-disabled="true"`、`opacity:.5`、不进入焦点顺序或不可激活；异步菜单显示骨架或底部状态行「加载中」，避免空白 224px 浮层。
- **Error / Empty（P）**：加载失败显示一行错误 +「重试」；无可用项时显示简短空态或直接不打开菜单；RTL 图标/文字 start 对齐；减弱动效即时出现。

### 3.10 设置行 / 开关

- **默认**：行高44/48/52/54px，圆角12px；开关 `role="switch" aria-checked`，36×22px；整行点击与开关点击不重复触发。
- **Hover / Active / Focus**：行 hover 次级底；开关 focus-visible outline；active 按压反馈；状态变化可加150–200ms过渡，减弱动效即时切换。
- **Disabled / Loading / Error（P）**：禁用整行或控件都 `disabled`/`aria-disabled` + `opacity:.5`；切换异步时开关不重复提交，失败回滚并 `role="alert"` 提示；加载用行内进度/sr-only 文本，不整页锁死。
- **长文案 / RTL**：标题单行或两行受控截断，说明文字可换行；行内图标/chevron 用逻辑属性翻转；中英混排标题不挤压开关。

### 3.11 资源库卡片

- **默认**：16:10 预览、圆角约19.9px（squircle）、信息条高65px；整卡点击层用 `button` 或 `role="button"` + `focus-visible` 内描边2px。
- **Hover / Active**：预览可轻微缩放但须 `motion-safe`；active 亮度/按压；不改变卡片圆角。
- **Focus / Disabled**：焦点内描边可见；禁用卡片 `aria-disabled` + `opacity:.5`；Loading 显示3列骨架 tile；Error 缩略图失败显示占位图标+重试；Empty 资源库空态标题+创建/上传动作。
- **长文案 / 混排 / RTL**：标题单行截断、副标可两行 clamp；混合语言不撑破信息条；RTL 信息图标/时间戳位置镜像；减弱动效关闭 hover 缩放。

### 3.12 提示条 / Toast / 错误条

- **P 级**：普通提示 `role="status"`（polite），错误 `role="alert"`（assertive），不要两者同时；Toast 自动消失前保证可读时间（≥5s）且可手动关闭/键盘聚焦；关闭按钮有可访问名；长文案换行、不覆盖输入框/关键操作；RTL 图标方向与关闭钮位置镜像；减弱动效下去掉滑入/淡入位移。

## 4. 通用约定

- **长文案**：默认单行截断用 `.muse-truncate`，多行用 `.muse-clamp-2/4`；必须提供完整文本入口（title/tooltip/详情页）或 aria 说明；绝对不要在按钮里用 `<br>` 或自然折行。
- **中英混排**：`min-width:0`、`overflow-wrap:anywhere`；英文单词/URL/长数字不撑破容器；中文按钮按字计数、英文按词计数（检查器已覆盖按钮规则）。
- **RTL**：优先使用逻辑属性（`padding-inline`、`margin-inline`、`inset-inline-start`、`text-align:start`）；镜像方向性图标与抽屉方向，不镜像品牌图标；`dir="rtl"` 下重新检查焦点框、把手和 Popover 定位。
- **减弱动效**：`@media (prefers-reduced-motion: reduce)` 或 `motion-reduce:` 下关闭位移/缩放/旋转/连续脉动与 Lottie，保留状态反馈与可访问播报。

## 5. 交付前状态自检

- [ ] 每个可交互组件都有 default / hover / active / focus-visible / disabled 五态，且没有任何状态只靠颜色传递信息。
- [ ] 表单、列表、弹层、聊天补了 loading / error / empty 三态（表里为 P 的项）。
- [ ] 长文案、中英混排、URL/代码块、200% 缩放不破版；RTL 如产品支持则检查逻辑属性。
- [ ] 开启系统“减弱动效”后没有位移/连续动画，状态变化和 live region 仍可感知。
- [ ] 深色主按钮白字对比度缺口按 [`accessibility.md`](accessibility.md) §6 处理；三级/四级文字未承载关键正文。
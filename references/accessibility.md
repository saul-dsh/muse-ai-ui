# 可访问性与键盘交互规范

> **证据等级**：B（原站源码/渲染 DOM 可见的焦点样式、ARIA 角色与 Radix 组件用法）+ P（本仓库要求生成界面补齐的焦点管理、键盘路径、对比度与减弱动效约束）。原站的运行时焦点陷阱、Esc 关闭与读屏播报未逐页实测，统一按 P 级实现并在交付时验收；见 [`evidence.md`](evidence.md)、[`coverage.md`](coverage.md)。

## 1. 原站已确认的可访问性做法（B 级）

| 项 | 原站证据 | 使用说明 |
| --- | --- | --- |
| 键盘焦点可见 | 按钮/图标钮/输入框 `focus-visible` 使用 `outline: 2px solid var(--fill-outline)`（浅色 `#1793ff`，深色 `#43a9ff`），部分组件 `outline-offset: 2px`；鼠标点击用 `focus:not-focus-visible:outline-none` 隐藏 | 生成界面保留键盘焦点外框；不要全局 `outline:none` |
| 禁用态 | 按钮 `disabled:cursor-not-allowed disabled:opacity-50`，大按钮登录提交 `disabled:opacity-30` | 禁用时同时设为原生 `disabled` 或 `aria-disabled="true"`，不能只改透明度 |
| 语义地标 | 聊天滚动区 `role="region" aria-label="聊天对话"`；桌面聊天流 `role="log"`；动态流 `role="log" aria-label="动态更新内容版本"`；移动底栏 `nav[aria-label="主导航"]` | 直接沿用语义元素，不用 `div` 模拟按钮/导航 |
| 列表与控件角色 | 点子列表 `role="list"` + `role="listitem"`；目标复选框 `button[role="checkbox"]` 带 `aria-label`；设置开关 `role="switch"`；分隔线 `role="separator"` | 复选框/开关必须同步 `aria-checked`；仅图标控件必须有可访问名 |
| 弹层与菜单 | 原站底部弹层为 Radix Sheet：`[role="dialog"][data-slot="sheet-content"]`，标题 `h2[data-slot="sheet-title"]` 视觉隐藏（`sr-only`，如「旁聊」「更多」「菜单」）；下拉为 Radix DropdownMenu：`role="menu"`、`role="menuitem"`；Dock 项使用 Radix Tooltip | 组件角色可复用；Radix 默认行为不等于本项目已验收，焦点陷阱/Esc/归还见 §2 |
| 触屏目标 | 视觉圆钮保持24/28/32/36px；触屏命中区要求≥44×44px（`assets/muse-kit.css` 的 `.muse-hit-44`） | 移动端底栏、行尾按钮、弹层关闭钮都要检查 |

## 2. 焦点管理（P 级硬约束）

### 2.1 模态弹层 / Bottom Sheet / Dialog

- 容器：`role="dialog" aria-modal="true"`，用 `aria-labelledby` 指向可见或 `.muse-sr-only` 标题；没有标题时用 `aria-label` 提供简短名称（如「旁聊选项」）。
- 打开时：把焦点移入弹层——优先第一个可操作控件（不是关闭按钮，除非弹层没有其他操作），或聚焦带 `tabindex="-1"` 的弹层标题/容器；禁止焦点留在背景。
- 焦点陷阱：`Tab` / `Shift+Tab` 在弹层内循环；弹层打开时给应用根节点加 `inert`（或等价的 `aria-hidden` + 不可聚焦），关闭后移除。
- 关闭：`Esc` 必须关闭（若正在提交/二次确认，可在确认层内继续处理，但要有明确取消路径）；点击遮罩关闭、拖拽关闭与 Esc 行为一致。
- 焦点归还：关闭后恢复到打开它的触发按钮；如果触发按钮已被删除，则回到同一区域的下一个逻辑焦点（例如列表标题、输入框）；嵌套弹层逐层归还，不能串层。
- 滚动与命中：背景滚动锁定；关闭按钮/把手仍要给键盘可达的关闭方式，不能只靠拖拽手势。

### 2.2 菜单 / DropdownMenu / Popover / Tooltip

- 触发器：`<button aria-haspopup="menu" aria-expanded="false" aria-controls="menu-id">`；展开后 `aria-expanded="true"`。菜单容器 `role="menu"`，项 `role="menuitem"`，分组用 `role="group"`，分隔线 `role="separator"`。
- 键盘：打开后焦点进入第一项；`↑/↓` 移动（循环），`Home/End` 首尾，`Enter/Space` 激活，`Esc` 关闭并把焦点还给触发器，`Tab` 关闭或离开菜单；禁用项保留可见但不可聚焦/激活。
- 非模态 popover 与 Tooltip：Tooltip 只作补充说明，不能是唯一可访问名称；触发器需要可访问名或 `aria-describedby`，`Esc` 可关闭提示，触屏不依赖 hover 才能看到关键信息。

## 3. 聊天流与动态更新（live region 策略）

- 聊天滚动区：`role="region" aria-label="聊天对话"`；消息列表：`role="log"`（隐式 `aria-live="polite"`），保持 DOM 顺序为时间顺序。
- 流式回复：不要对每个 token 更新 live region 或把整段聊天设为 `aria-live="assertive"`。生成期间给当前助手消息/容器加 `aria-busy="true"`，完成后设回 `false`；在单独的 `.muse-sr-only` 状态节点用 `role="status"`（或 `aria-live="polite"`）播报「正在生成回复」「回复已完成」，节流到状态变化而不是逐字。
- 错误：发送失败/生成失败在消息附近显示错误文案并提供「重试」；用 `role="alert"` 或 `aria-live="assertive"` 只播报一次错误摘要，避免整块错误堆栈重复播报。
- 新消息定位：新消息到达后不要强制抢占用户正在输入的焦点；用户主动发送后焦点回到输入框并保持可继续输入。动态流/列表加载更多沿用同一思路：追加内容用 `role="log"` 或状态节点播报「已加载 N 条」，不要每次滚动重复播报。
- 输入区：`textarea` 需有关联 label（可见 `<label>` 或 `aria-label="消息输入"`）；发送按钮提供可访问名；加载/禁用时用 `aria-disabled` 或 `disabled`，不要只改颜色。

## 4. 可访问名称、状态与表单

- 仅图标按钮：必须有可见文本、`aria-label` 或指向有效非空文本的 `aria-labelledby`；`title` 不能作为唯一名称；装饰性 SVG `aria-hidden="true"` 且不参与焦点。
- 图片：`<img>` / `<input type="image">` 必须有 `alt`；装饰图片 `alt=""`。检查命令：`python scripts/check_content_rules.py <路径>`。
- 状态属性：菜单/弹层触发器 `aria-expanded`；当前页面 `aria-current="page"`；开关 `role="switch" aria-checked`；切换按钮 `aria-pressed`；复选框 `role="checkbox" aria-checked`；加载 `aria-busy`；禁用 `disabled`/`aria-disabled`；无效表单 `aria-invalid="true"` + `aria-describedby` 指向错误文本。
- 表单：每个输入有 label（占位符不是 label）；错误文本紧邻对应字段并用 `aria-describedby` 绑定；成功/失败提示用 `role="status"` / `role="alert"`；必填用 `required`/`aria-required` 而不是只加星号。
- 加载与空态：骨架屏/旋转图标 `aria-hidden="true"`，旁边用 `.muse-sr-only` 提供「加载中」；空状态给出标题、原因和一个可执行动作，不能只放一张插画。

## 5. 键盘顺序与触屏命中区

- 不用正值 `tabindex`；DOM 顺序与视觉阅读顺序一致（桌面按 Dock → 侧栏 → 聊天区/输入区 → 右面板；移动按顶栏 → 内容 → 底栏 → 弹层）。
- 所有点击行为用原生 `<button type="button">` / `<a href>` / 表单控件；自定义可点击行必须有 `role="button"`、`tabindex="0"`、Enter/Space 处理，并保留禁用态语义。
- 焦点可见：`focus-visible` 2px `--fill-outline` 外框，offset 2px（输入框可 0–2px）；深色/浅色都要检查，焦点轮廓与相邻背景对比≥3:1。
- 触屏命中区：可点击目标≥44×44px；视觉尺寸可保持24/28/32/36px，用 `.muse-hit-44` 或内边距扩大；相邻目标间距尽量≥8px。
- 模态内不出现背景 tab 停靠点；抽屉/弹层关闭后不把焦点丢到 `body`。

## 6. 对比度：原站令牌核验与已知缺口

以下为按 sRGB 相对亮度手算的近似对比度（浅色底 `#fcfcfc`，深色底 `#181819`；半透明色先与底色混合）：

| 组合 | 对比度 | WCAG 2.2 AA 结论 | 使用边界 |
| --- | --- | --- | --- |
| `--text-primary` 浅/深 | 18.39 / 17.74 | 通过 | 正文、标题默认 |
| `--text-secondary` 浅/深 | 5.29 / 5.40 | 通过（正文4.5:1） | 辅助文字可承载关键信息 |
| `--text-tertiary` 浅/深 | 2.50 / 3.38 | **不通过正文4.5:1** | 只用于占位符、非关键提示；关键信息改用 primary/secondary |
| `--text-quaternary` 浅/深 | 2.00 / 2.69 | **不通过** | 只用于装饰/禁用类图标，不承载正文 |
| `--text-primary-link` 浅/深 | 5.42 / 5.62 | 通过 | 链接文字 |
| `--text-destructive` 浅/深 | 5.86 / 5.16 | 通过 | 危险操作/错误文字 |
| 白字 on `--hatch-primary-action-background` 浅色 `#0064d4` | 5.57 | 通过（4.5:1） | 主按钮浅色默认 |
| 白字 on `--hatch-primary-action-background` 深色 `#1793ff` | 3.16 | **不通过正文4.5:1（仅过大字3:1）** | 16px/500主按钮白字不达AA；见下方处理方案 |
| 焦点描边 `--fill-outline` 浅/深 | 3.08 / 7.06 | 通过非文本3:1 | 焦点边框/控件边界 |
| 白字 on 深色用户气泡 `#0074e8` | 4.50 | 刚好通过正文4.5:1 | 默认 `--chat-user-text` 用 `--text-primary` 白字；不要再降低字色透明度，也不要换深色字（约4.19:1，不通过） |

**深色主按钮处理（P）**：原站深色主操作背景 `#1793ff` 配白字只有约3.16:1。若项目声明 WCAG 2.2 AA，必须二选一并在 PR 说明：① 深色主按钮前景改深色文字（如 `#111112`，约5.98:1）；② 深色白字按钮背景压深到 `#0064d4`（约5.57:1），把 `#1793ff` 留给链接、图标与焦点。不要两套同时用导致同一页面主操作颜色不一致。非关键装饰、禁用态可豁免，但禁用文本仍需可辨认。

## 7. 减弱动效与无障碍降级（P）

- 尊重 `prefers-reduced-motion: reduce`：抽屉/底部弹层/路由过渡/View Transitions 直接切到终态或使用≤1ms；Dock Lottie 与入场动画不自动播放，显示静态终帧；目标追踪点脉动、滚动条淡入、卡片 hover 位移/缩放关闭；`scroll-behavior: auto`。
- 保留必要状态反馈：用即时颜色/边框/文本变化替代位移与缩放，不要用“完全无反馈”代替降级。
- `aria-live` 与 `aria-busy` 行为不受减弱动效影响；加载状态必须有文本或 `role="status"` 兜底，不能只靠旋转动画。
- 纸面检查：原站 `motion.md` §7 的 `motion-safe:` / `motion-reduce:` 规则属于 B 级源码约定，运行时回归由后续浏览器测试补证。

## 8. Windows 桌面壳补充（C + P）

- UIA 可访问名称：自绘标题栏按钮（最小化/最大化/关闭）、Dock 项、设置项必须有可读名称；原生壳导航控件不能只在 WebView 画图标。
- `windowControlsTopInset`：标题栏热区与顶部留白不重叠、不遮挡内容；窗口最大化/还原后重新计算。
- 高对比度模式（`forced-colors: active`）：关键边界/焦点不能只依赖背景色或 box-shadow；用 `outline` 或 `border` 并保留系统色映射；在 Windows 设置里开启高对比度后逐项检查。
- 状态：Windows 桌面端无 `prefers-reduced-motion` 自动映射时，应用内“减少动效”设置要与系统设置一致，且影响 Dock 动画、遮罩和页面切换。

## 9. 交付前可访问性验收清单

- [ ] 只用键盘可完成：打开菜单/弹层 → 操作 → Esc 关闭 → 焦点回到触发按钮；没有背景 tab 停靠点。
- [ ] 所有交互元素 `:focus-visible` 清晰可见；鼠标点击不出现多余焦点框；没有 `outline: none` 无替代。
- [ ] 仅图标按钮都有可访问名；`img` 有 `alt`；表单输入有 label/错误关联。
- [ ] 弹层 `role="dialog" aria-modal="true"` + 标题；菜单触发器 `aria-expanded`；开关/复选/当前页状态属性正确。
- [ ] 聊天流 `role="log"`、生成中 `aria-busy`、状态播报不逐 token 刷屏；错误有 `role="alert"` 或状态节点。
- [ ] loading / disabled / error / empty / 长文案 / 中英混排 / RTL / 减弱动效 已按 [`states.md`](states.md) 补齐并抽查。
- [ ] 正文与关键控件对比度达 AA；三级/四级文字未承载关键信息；深色主按钮白字缺口已按 §6 处理或明确记录。
- [ ] 触屏目标≥44×44px；移动端软键盘与安全区按 [`mobile-device-checklist.md`](mobile-device-checklist.md) 在真机验证并回填结果。

> 自动检查目前覆盖按钮可访问名、`aria-labelledby` 悬空引用、图片 `alt` 与 CTA 截断（`scripts/check_content_rules.py`）；焦点陷阱/Esc/焦点归还、对比度、live region 与多宽度渲染将由后续 Playwright 测试补证。
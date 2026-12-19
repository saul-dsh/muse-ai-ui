# 令牌 tokens（颜色 / 字体 / 圆角 / 间距 / 阴影）

来源：muse.ai 主样式表 `2m8dosk9fx5kc.css` 与落地页样式表。变量名保留原站前缀（`--ai-gray-*`、`--hatch-accent`、`--chat-user-bubble`…），可直接照搬到自己的 token 文件。

> 本文件中带 `TOKENS:*` 注释标记的表格由 [`tokens/tokens.json`](../tokens/tokens.json) 生成，修改令牌只改 JSON，再运行 `python scripts/sync_tokens.py`；CI 用 `sync_tokens.py --check` 校验是否漂移。`assets/muse-tokens.css` 同样由该脚本生成。

> **证据等级**：A+B（2026-12-15 原站主样式表 + 登录态计算值；深色为 2026-12-16 真 Chrome 强制 `.dark` 复测关键界面）+ C（Windows 6.33 复核仅静态确认令牌与 Web 一致）；未逐页复测的深色界面为 D 级令牌推导。见 [`evidence.md`](evidence.md)、[`coverage.md`](coverage.md)。

## 1. 灰阶 `--ai-gray-*`（冷调中性色，数值越小越浅）

<!-- TOKENS:greys:start — generated from tokens/tokens.json -->

| 令牌 | 值 | 令牌 | 值 | 令牌 | 值 |
| --- | --- | --- | --- | --- | --- |
| `--off-white` | `#fcfcfc` | `--ai-gray-800` | `#4b4d4f` | `--ai-gray-300` | `#b5b7bb` |
| `--white` | `#fff` | `--ai-gray-750` | `#525456` | `--ai-gray-250` | `#c4c6c9` |
| `--black` | `#000` | `--ai-gray-700` | `#5c5e61` | `--ai-gray-200` | `#d1d3d5` |
| `--ai-gray-1100` | `#111112` | `--ai-gray-650` | `#686a6e` | `--ai-gray-150` | `#e0e2e4` |
| `--ai-gray-1075` | `#181819` | `--ai-gray-600` | `#717477` | `--ai-gray-100` | `#e9eaeb` |
| `--ai-gray-1050` | `#1f1f20` | `--ai-gray-550` | `#818487` | `--ai-gray-075` | `#eeeff0` |
| `--ai-gray-1000` | `#28292b` | `--ai-gray-500` | `#8f9296` | `--ai-gray-050` | `#f3f4f5` |
| `--ai-gray-950` | `#323435` | `--ai-gray-450` | `#989b9e` | `--ai-gray-025` | `#fafafa` |
| `--ai-gray-900` | `#383b3d` | `--ai-gray-400` | `#a1a4a8` |  |  |
| `--ai-gray-850` | `#454548` | `--ai-gray-350` | `#acafb2` |  |  |

<!-- TOKENS:greys:end -->

带透明度的文字灰（浅色）：

<!-- TOKENS:alpha_greys:start — generated from tokens/tokens.json -->

| 令牌 | 值 | 用途 |
| --- | --- | --- |
| `--ai-gray-a650` | `#00040996` | 次级文字 `text-secondary` |
| `--ai-gray-a750` | `#000207ad` | 强调次级 `text-secondary-emphasized` |
| `--ai-gray-a400` | `#0007115e` | 三级文字 `text-tertiary` |
| `--ai-gray-a300` | `#0008144a` | 四级文字 `text-quaternary` |
| 深色对应 | `#f2f7ff87` / `#f1f7ff6e` / `#f1f6ff61` / `#f0f6ff4f` | `ai-gray-dark-a550/650/700/800` |

<!-- TOKENS:alpha_greys:end -->

## 2. 色相刻度

<!-- TOKENS:hues:start — generated from tokens/tokens.json -->

- 蓝（主强调）`--blue-*`：025 `#f5fbff` · 050 `#e6f7ff` · 100 `#cbf1ff` · 150 `#b8eaff` · 200 `#98dcff` · 300 `#68bfff` · 400 `#43a9ff` · 500 `#1793ff` · 550 `#007ffd` · 600 `#006ee4` · **650 `#0064d4`** · 700 `#0058be` · 750 `#004eab` · 800 `#00489d` · 900 `#00377b` · 1000 `#002659` · 1100 `#00102c`
- 绿 `--green-650 #008200` / 500 `#07b123` / 400 `#40c246`；红 `--red-650 #c01f37` / 500 `#fa4758` / 400 `#ff6972`；橙 `--orange-650 #c65323` / 500 `#f1916e`；黄 `--yellow-550 #e2a20a`；紫 `--purple-650 #8523c6`；粉 `--pink-650 #c62385`
- Teal `#009292`（550）/ `#00b6ac`（400），用于反应表情等点缀。
- 另有 Tailwind 色板 `--color-blue-650 #0069d9` 等，与上面 `--blue-650 #0064d4` **不同**；品牌强调用 `--blue-650`。

<!-- TOKENS:hues:end -->

## 3. 语义色（浅色默认 / `.dark` 覆盖）

<!-- TOKENS:semantic:start — generated from tokens/tokens.json -->

| 语义令牌 | 浅色 `.light` | 深色 `.dark` | 说明 |
| --- | --- | --- | --- |
| `--bg-primary` | `#fcfcfc` | `#181819` | 页面底 |
| `--bg-secondary` | `#f3f4f5` | `#181819` | 次级底（聊天背景） |
| `--wash` | `#f3f4f5` | `#1f1f20` | 代码块/淡底 |
| `--fill-primary` | `#fff` | `#28292b` | 主面（助手气泡浅色、卡片） |
| `--fill-primary-elevated` | `#fff` | `#ffffff1f` | 凸起主面（分段控件滑块） |
| `--fill-secondary` | `#f3f4f5` | `#28292b` | 次级面（悬停底、图标底） |
| `--fill-secondary-elevated` | `#0000000d` | `#ffffff1f` | 半透明叠加面（输入框、hover） |
| `--fill-secondary-elevated-hover` | `#00000013` | `#ffffff26` | 悬停 |
| `--fill-secondary-elevated-pressed` | `#0000001a` | `#ffffff2e` | 按下 |
| `--fill-tertiary` | `#f3f4f5` | `#525456` | 三级面 |
| `--fill-divider` | `#0000001a` | `#ffffff1f` | 分隔线/描边（10%–12%） |
| `--media-protection-border` | `#0000001a` | `#ffffff1f` | 媒体0.5px外框描边（原站 `--black-a100` / `--white-a100`）；资源库卡片1px描边深色实际是白6%，不是它 |
| `--fill-highlight` | `#ffffffa3` | `#ffffff0d` | 高光描边 |
| `--fill-blur-thick` | `#ffffffc2` | `#383838cc` | 毛玻璃厚（输入框、下拉菜单深色底） |
| `--fill-blur-regular` | `#ffffffa3` | `#0000004d` | 毛玻璃中 |
| `--fill-blur-thin` | `#ffffff8a` | `#00000026` | 毛玻璃薄 |
| `--fill-blur-ultrathin` | `#ffffff6b` | `#ffffff0f` | 毛玻璃极薄（弹层遮罩：浅 rgba(255,255,255,.42) → 深 rgba(255,255,255,.06)） |
| `--fill-inverted` | `#111112` | `#fff` | 反色面（配 `--text-on-inverted`） |
| `--fill-outline` | `#1793ff` | `#43a9ff` | 焦点描边色 |
| `--text-primary` | `#111112` | `#fff` | 主文字 |
| `--icon-primary` | `#111112` | `#fff` | 主图标（跟随 `--text-primary`） |
| `--text-secondary` | `#00040996` | `#f2f7ff87` | 次级文字 |
| `--icon-secondary` | `#00040996` | `#f2f7ff87` | 次级图标（跟随 `--text-secondary`） |
| `--text-secondary-emphasized` | `#000207ad` | `#f1f7ff6e` | 强调次级 |
| `--text-tertiary` | `#0007115e` | `#f1f6ff61` | 三级（占位符） |
| `--icon-tertiary` | `#0007115e` | `#f1f6ff61` | 三级图标（跟随 `--text-tertiary`） |
| `--text-quaternary` | `#0008144a` | `#f0f6ff4f` | 四级 |
| `--icon-quaternary` | `#0008144a` | `#f0f6ff4f` | 四级图标（跟随 `--text-quaternary`） |
| `--text-white` | `#fff` | `#fff` | 白色文字 |
| `--text-on-inverted` | `#fff` | `#111112` | 反色面上的文字 |
| `--text-primary-link` | `#0064d4` | `#1793ff` | 链接 |
| `--text-destructive` | `#c01f37` | `#fa4758` | 危险 |
| `--text-success` | `#008200` | `#07b123` | 成功（“已连接”） |
| `--text-warning` | `#c65323` | `#f1916e` | 警告 |
| `--fill-warning` | `#eab30826` | `#fbbf2426` | 警告底（深色是黄24的15%透明，不是浅色值） |
| `--fill-success` | `#22c55e26` | `#22c55e26` | 成功底 |
| `--fill-destructive` | `#fde8e8` | `#dc262626` | 危险底 |
| `--scroll-thumb` | `#0000006e` | `#ffffff5c` | 滚动条滑块 |

<!-- TOKENS:semantic:end -->

### 强调色（`--hatch-accent-*`）

<!-- TOKENS:accent:start — generated from tokens/tokens.json -->

| 令牌 | 浅色 | 深色 |
| --- | --- | --- |
| `--hatch-accent` | `#0064d4` | `#4b93ff` |
| `--hatch-accent-hover` | `#004eab` | `#82b4ff` |
| `--hatch-accent-muted` | `#007ffd` | `#4b93ff` |
| `--hatch-accent-bg` | `#0064d40f` | `#4b93ff1f` |
| `--hatch-accent-border` | `#0064d433` | `#4b93ff40` |
| `--hatch-accent-btn-bg` | `#0064d41a` | `#4b93ff26` |
| `--hatch-accent-btn-bg-hover` | `#0064d429` | `#4b93ff40` |
| `--hatch-accent-btn-border` | `#0064d44d` | `#4b93ff59` |
| `--hatch-primary-action-background` | `#0064d4` | `#1793ff` |
| `--hatch-primary-action-foreground` | `#fff` | `#fff` |
| `--hatch-accent-solid-action` | `#0064d4` | `#0064d4` |

<!-- TOKENS:accent:end -->

- 渐变（品牌标记等）：`#7cc9ff → #0088ff`，深浅同。
- 原站 `--hatch-accent-caret` 取 `#007ffd` / `#4b93ff`，本地对应 `--hatch-accent-muted`（未单列 CSS 变量）。

主操作按钮（默认蓝色 accent，2026-12-16 深色实测计算值）：`--hatch-primary-action-background` 浅色 `#0064d4`（blue-650）→ 深色 `#1793ff`（blue-500）；前景白 `#fff` 两套主题不变（`[data-accent-color=monochrome]` 时才反色）。另有 `--hatch-accent-solid-action`（邀请弹层「复制推荐链接」用）深色下仍保持 `--blue-650 #0064d4`，与前者不同。

### 聊天专用（`--chat-*`）

<!-- TOKENS:chat:start — generated from tokens/tokens.json -->

| 令牌 | 浅色 | 深色 | 说明 |
| --- | --- | --- | --- |
| `--chat-user-bubble` | `#cbe5ff` | `#0074e8` | 用户气泡底 |
| `--chat-user-text` | `#111112` | `#fff` | 用户气泡字色（浅色下是黑字） |
| `--chat-agent-bubble` | `#fff` | `#252628` | 旧令牌；DOM 里气泡实际取 `--hatch-agent-bubble-bg`，深色实测结果见下 |
| `--chat-agent-text` | `#111112` | `#fff` | 助手气泡字色 |
| `--chat-background` | `#f3f4f5` | `#181819` | 聊天区底 |
| `--hatch-agent-bubble-bg` | `#e9eaeb` | `#1f1f20` | 助手气泡底（深色实测 rgb(31,31,32)） |
| `--hatch-chat-bubble-corner-cap` | `60%` | `60%` | 气泡角帽上限 |

<!-- TOKENS:chat:end -->

- 气泡圆角：`22px` 四角（连续曲率），见 `components.md`。
- 2026-12-16 深色实测提醒：若登录账号通过 `<html>` 内联 `--chat-*` 变量自定义聊天配色，内联样式优先级高于 `.dark` 覆盖，深色下用户气泡仍显示自定义色。上表是站点默认令牌；复刻时按表取值，不要照抄账号自定义值。
- 深色下助手气泡实测 `rgb(31,31,32)`（`#1f1f20`）、气泡文字 `#fff`；移动端输入胶囊与桌面输入框深色底实测 `rgba(56,56,56,.8)`（`#383838cc` = `--fill-blur-thick` 深色值）；桌面/移动底栏与面板底 `#181819`。
- 2026-12-16 真 Chrome `.dark` 复测：设置子页/文件库空间视图/空间详情/目标与动态选项/点子菜单与详情/动态编辑弹窗全部落在上表值内：sheet 底 `#181819`、次灰 `rgba(242,247,255,.53)`、行内圆钮/卡片外层/取消钮 `rgba(255,255,255,.12)`、设置卡分隔 `rgba(255,255,255,.06)`、下拉菜单底 `rgba(56,56,56,.8)` + blur60、链接/主操作 `#1793ff`、危险 `#fa4758`；动态编辑弹窗的 textarea 深色取 `--bg-secondary` = `#181819`（与弹窗表面同值，浅色为 `#f3f4f5`）。

## 4. 字体与字级

- `--font-sans: ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"`（Web系统栈，Web站点不加载自定义字体）
- `--font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace`
- Windows桌面版：`html[data-hatch-windows-host]` 把 `--font-optimistic` 覆盖为 `"Optimistic AI VF", system-ui, sans-serif`（本地woff2：400 600 normal display block + 400 italic block），`--font-optimistic-mono` 覆盖为 `"Optimistic Mono VF", ui-monospace, monospace`（300 800 normal display swap）；`body` 字族 `var(--font-optimistic),"Optimistic",system-ui,sans-serif`。字体文件不随仓库分发，缺失时按变量回退系统字体。详见 `windows-app.md` §3。
- 字重：400 normal / 500 medium / 600 emphasized（无 700+，除极少数 bold 变体）
- 字距：`--tracking-tight -.025em`；标题特调 `-.01em`（landing display）
- 数字均用 `font-variant-numeric: tabular-nums`（右面板时间/频率）

主要字级（`text-*` 工具类；命名格式 `text-{级别}[-{字重}]`）：

<!-- TOKENS:type_scale:start — generated from tokens/tokens.json -->

| 类 | 字号/行高 | 字重 | 典型用途 |
| --- | --- | --- | --- |
| `text-title-1` / `-medium` / `-emphasized` | 30/34 | 400/500/600 | 页面大标题 |
| `text-title-2` | 24/29 | 400 |  |
| `text-title-2-medium` | 22/28 | 500 | 右侧形象名（示例：{助手名}） |
| `text-title-2-bold` | 22/32 | 700 |  |
| `text-title-3` / `-medium` / `-emphasized` | 18/26 | 400/500/600 | 卡片标题 |
| `text-body` / `-medium` / `-emphasized` | 16/22 | 400/500/600 | 常规正文、主按钮 |
| `text-body-status` / `-medium` | 17/22 | 400/500 | 形象状态（“已连接”） |
| `text-response` / `-medium` / `-emphasized` | 16/26 | 400/500/600 | 聊天回复正文 |
| `text-subheadline` / `-medium` / `-emphasized` | 14/20 | 400/500/600 | 列表行、按钮文字 |
| `text-subheadline-large` / `-medium` | 15/20 | 400/500 |  |
| `text-footnote` / `-medium` / `-emphasized` | 13/18 | 400/500/600 | 辅助说明、任务摘要 |
| `text-caption-1` / `-emphasized` | 12/16 | 400/600 | 时间戳、分隔日期 |
| `text-caption-2` / `-medium` / `-emphasized` | 11/13 | 400/500/600 | 引用来源小字 |
| `text-citation-medium` | 8/10 | 500 | 引用角标 |
| 输入框专用 | 15/24 | 400 | 应用内 textarea / 占位符（`text-[15px] leading-[24px]`） |

<!-- TOKENS:type_scale:end -->

落地页专用字级（`text-*landing-*`）见 `landing.md`。

## 5. 圆角

`--radius-N: calc(Npx * var(--radius-density))`，密度默认 1 ⇒ `rounded-N` 就是 N px。另有 Tailwind 命名：`--radius-sm .25rem / md .375rem / lg .5rem / xl .75rem / 2xl 1rem / 3xl 1.5rem / 4xl 2rem`。

站内高频取值：`4`（滚动条滑块）· `6`（小标签）· `10`（任务行）· `12`（会话行）· `16`（分段控件滑块、小卡片）· `18`（名牌/浮签）· `20`（落地页输入框）· `22`（气泡）· `24`/`28`/`32`（大卡片、输入胶囊）· `full`（按钮、标签、头像）。

`squircle-N` 是带连续曲率的圆角（`corner-shape` 或超椭圆 mask），卡片常用 `squircle-24 / 32`。

## 6. 间距与尺寸

- `--spacing: calc(4px * var(--spacing-density))`，密度 1 ⇒ 间距 n = n×4px（0.5=2、1=4、1.5=6、2=8、2.5=10、3=12、3.5=14、4=16、5=20、6=24、8=32、10=40、12=48、16=64）。
- 常用固定高：`h-9` 36（按钮/行）、`h-11` 44（大按钮/登录标题占位）、`h-12` 48（大输入）、`h-[54px]`（落地页输入）、`h-15` 60（聊天顶部条）、`h-44` 176（顶部渐隐层）、`h-4` 16、`h-px` 1。
- 常用方形：`size-6` 24 · `size-7` 28 · `size-8` 32 · `size-9` 36 · `size-10` 40 · `size-14` 56。
- 容器：`max-w-3xl` 768（聊天列、输入框）· `max-w-102` 408（落地页登录面板）· `max-w-80` 320 · `max-w-md` 448 · 侧栏 `w-[280px]` · 右面板 `min-w-[312px]` · 形象列 `w-64` 256 · Dock 占位 72。
- 断点（Tailwind 默认）：`sm 40rem(640)` · `md 48rem(768)` · `lg 64rem(1024)` · 另有 `touch:`（粗指针/触屏）与 `max-lg:`。

## 7. 高度/模糊/阴影

<!-- TOKENS:shadows:start — generated from tokens/tokens.json -->

| 令牌 | 值 |
| --- | --- |
| `--shadow-elevation-0` | `none` |
| `--shadow-elevation-1` | `0 2px 8px 0 #11111214, 0 2px 16px 0 #1111120a` |
| `--shadow-elevation-2` | `0 4px 12px 0 #1111121f, 0 6px 24px 0 #11111214` |
| `--shadow-elevation-3` | `0 6px 16px 0 #11111229, 0 8px 32px 0 #1111121f` |
| `--shadow-invite-panel` | `0 0 12px #0000000a, 0 12px 60px #0000001f, inset 0 1px 0 var(--fill-highlight)` |
| `--blur-elevation-01` | `36px` |

<!-- TOKENS:shadows:end -->

- 命名说明：原站 `--shadow-elevation-1` 别名 `--shadow-blur-elevation-01`；邀请弹层阴影在本地 CSS 中为 `--shadow-invite-panel`（旧文档误写为 `--shadow-hatch-invite-panel`）。
- 头像圆环阴影（浮窗）：`0 0 6px 0 rgba(0,0,0,.03), 0 6px 30px 0 rgba(0,0,0,.07)`
- 头像内描边：`inset 0 0 0 1px var(--avatar-media-protection-border)`（`#0000001a`）

## 8. 动效令牌

`--ease-in: cubic-bezier(.4,0,1,1)` · `--ease-out: cubic-bezier(0,0,.2,1)` · `--ease-in-out: cubic-bezier(.4,0,.2,1)` · 站点另有强缓动 `cubic-bezier(.15,1,.4,1)`。详见 `motion.md`。

## 9. Windows 桌面版

- 颜色、字级、圆角、阴影令牌与Web端相同，不改数值；桌面版不引入第二套色板。
- 首帧主题由内联脚本读取 `prefers-color-scheme` 切换 `.dark`/`.light`，原生 `setTheme()` 可再覆盖；支持 `blue/green/red/purple/pink/orange/monochrome` 强调色（`data-accent-color`）。
- 复刻时的**主题三态**：偏好存 `system` / `light` / `dark`；`system` 时监听 `matchMedia('(prefers-color-scheme: dark)')` 变化实时切换；`light`/`dark` 为固定偏好，系统主题变化不得覆盖用户选择。应用内切换后要同时通过原生桥接同步标题栏与 Mica/背景（例如 pywebview 通过 js_api 调 DWM 20/38 属性），系统主题变化回调只重刷当前应用主题。
- 桌面壳硬尺寸：Dock宽78px（Web 72px）、Dock头像槽高72px含`pt-4`、窗口顶部留白 `windowControlsTopInset`（兜底 full-app 28px / thread 56px / 其他0）、默认聊天列最小宽480px、设置主面板 `min-w-0`。
- 字体覆盖与本地Optimistic字面见 §4、`windows-app.md` §3；CSS补充层见 `assets/muse-windows.css`。
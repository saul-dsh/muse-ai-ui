# 动效 motion（时长 / 曲线 / 关键帧 / 滚动动效）

> **证据等级**：B（原站 CSS/JS 关键帧、类名、时长与曲线规则）+ C（6.33 安装包反解 Dock Lottie JSON）；未做逐场景录屏测帧。减弱动效仅源码规则可见，未逐页做运行时验证；实际帧率与低端设备表现未测。见 [`evidence.md`](evidence.md)、[`coverage.md`](coverage.md)。

## 1. 四条曲线

| 名称 | 值 | 用途 |
| --- | --- | --- |
| `--ease-in-out`（默认） | `cubic-bezier(.4,0,.2,1)` | 颜色/底色/宽高/网格行高/滑块位移等常规状态过渡 |
| `--ease-out`（进场） | `cubic-bezier(0,0,.2,1)` | 元素进入、显现 |
| `--ease-in`（退场） | `cubic-bezier(.4,0,1,1)` | 元素离开 |
| 强曲线 | `cubic-bezier(.15,1,.4,1)` | 视图切换组（100ms）、Dock 按钮入场（300ms）；Landing 的 `animate-in fade-in-0 zoom-in-95` |

`ease-in-out` 的别名 `ease-[ease]` 只用于滚动条淡入。

## 2. 时长清单

| 时长 | 用在哪 |
| --- | --- |
| `100ms`（`.1s`） | 按下反馈瞬间（`.dock-system-icon:active`、`active:brightness`、`space-icon:active`）；View Transition 组动画；右面板形象区 `opacity` 切换 |
| `150ms` | 圆图标按钮 `transition-transform duration-150 ease-in-out`；折叠图标旋转 `duration-200` 之外的通用交互；聊天顶部渐隐 `transition-opacity duration-150`；状态弹层 `opacity .15s` |
| `180ms` | Dock 图标逐项显现：`.18s ease-out both hatch-dock-icon-reveal` |
| `200ms` | 最多：背景/透明度 `duration-200`、空间图标 `filter .2s`、分组折叠 `grid-template-rows 200ms`、侧栏宽 `width 200ms ease-in-out`、悬浮形象位移 `transform 200ms cubic-bezier(.4,0,.2,1)`、hover 透明度 `.2s` |
| `300ms` | 滚动条淡入 `duration-300`；Dock 按钮入场 `duration-300 ease-[cubic-bezier(.15,1,.4,1)]`；头像淡入 `duration-300 ease-out` |
| `400ms` | 落地页头像「按住」计数动画 `.4s linear forwards`（`@property --landing-rebus-hold`） |
| `500ms` | 落地页主题切换区块：`background-color, border-color, color, fill, stroke` `.5s ease-in-out` |
| Windows桌面版特例 | 全屏对话框遮罩、内容区遮罩、`quick-search-scrim` 用 `[[data-hatch-windows-app]_&]:duration-150` 把源码类里的 `duration-1000` 覆盖为 **150ms**；Windows下不启用移动端抽屉/底部弹层500/300ms |

> Windows 桌面版其余动效（150/200/300ms、曲线、Dock入场180ms、空间图标缩放150ms、减弱动效）与Web端相同，详见 `windows-app.md` §8。桌面版移动端检测被禁用，因此移动端Sheet动画不会在Windows窗口里出现。

## 3. 状态反馈（按钮/图标/行的默认动效）

- 胶囊按钮：`transition` 不写死，直接 `hover:brightness-95 active:brightness-90`（浅色）/ `hover:brightness-110 active:brightness-95`（深色）；应用内更轻：`hover .99 → active .975`，深色 active `.90`。
- 圆图标按钮：`hover:bg-fill-secondary`（或 `fill-secondary-elevated`）+ `active:brightness(.965)`（深色 `.9`）。
- Dock 提示气泡：Radix Tooltip `fade-in-0 zoom-in-95 slide-in-from-left-2`（约150ms，从左侧 -8px 滑入并 95%→100% 放大），0延迟，`side=right sideOffset=-4`，`skipDelayDuration=1500`（在相邻项间快速移动时即时切换，不重复动画）；关闭淡出同上反向。
- `.dock-system-icon`：默认 `opacity:.95`；`[data-active=true]`、`:hover`、`.group:hover` → `1`；`:active` → `1` 且 `transition-duration:.1s`。
- 空间图标：`opacity:.9; transition: filter .2s`；hover `brightness(1.1)` + opacity 1；active `brightness(1.2)` + `transition: filter .1s`；外层 `group-hover:scale-[1.15]` 150ms ease-out。
- 消息操作栏：`opacity-0 scale-95` → `group-hover/msg` / `focus-within` / `[data-state=open]` 时 `opacity-100 scale-100`，`transition-[opacity,scale]`（默认 150ms）。
- 列表行/任务行：仅背景色过渡（`transition-colors` 或默认）。
- 移动端路由页行：点子行 `hover:bg-fill-secondary`（过渡 `transition-colors` 150ms）；目标行 hover `fill-secondary` / active `fill-secondary-elevated`；目标类别行与弹层菜单项同理。列表行的「更多」圆钮不做底色 hover，只做 150ms 的 `transition-transform`。
- 表情反应钮（消息菜单）：28×28 圆钮，`transition-transform` + `hover:scale-125`。
- 资源库卡片：整卡 hover 叠一层 `fill-secondary-elevated-hover/50` 半透明遮罩（`transition-colors` 150ms）；行尾「更多选项」容器 `opacity-0` → `group-hover`/`group-focus-within` 时 `opacity-100`。
- 滚动条滑块：`opacity-0` + `transition-opacity duration-300 ease-[ease]`；`group-hover/scroller` 时 `opacity-100 duration-0`（悬停即时出现）。
- **Dock 系统导航图标（Muse 6.33.100.0 安装包静态反解 Lottie JSON，证据等级 C）**：`chat / search / feed / ideas / goals / library / connections` 不是静态 SVG，而是**按图标语义设计的一次性线性 Lottie 微动效**，不是把所有路径机械描一遍：
  - `SystemChat` 65帧/60fps≈1.08s：4层，气泡层轻微旋转位移，3个点依次缩放弹出回弹（像“正在输入”提示）。
  - `SystemSearch` 51帧≈0.85s：镜圈与手柄两条 trim path 描出。
  - `SystemIdeas` 65帧：母控制层旋转，灯泡线稿 + 灯泡实心点 + 光线层 trim 描出。
  - `SystemGoals` 65帧：母层旋转，勾选框与对勾 trim 描出（对勾最后画出）。
  - `SystemLibrary` 65帧：圆、方、菱形、三角四个形状各自 trim path 依次描出。
  - `SystemConnections` 60帧：双人组微旋转/缩放；`SystemFeed` 61帧：遮罩擦除式显影。
  - 触发与重播（`l2r()` + `$fn`）：Lottie 懒加载，`pointerenter`（挂在整行点击区）或 `focus` 调 `play()`；**播放中重复触发会被忽略**（`s.current`），`onComplete` 调 `stop()` 复位，所以离开后再进入会从开头重播；**不在路由切换时自动重播、不做整图标缩放**。
  - 尺寸：Lottie 画框 32px、渲染器 `svg`、`loop=false`、停末帧；深色下 Lottie 层 `dark:invert`。`SystemChat` 60fps/65帧；缩放系数 `SystemChat 1.063 / SystemSearch 1.048 / SystemFeed 1.008 / SystemIdeas .919 / SystemGoals .705 / SystemLibrary 1.023 / SystemConnections 1.006`，`SystemFeed` 起始帧6其余0。
  - 无 Lottie 资源时的 SVG 近似原则：每个图标单独设计语义顺序（如首页屋顶→墙→门、打板眼廓→瞳孔落点、龙虎榜主星→副星、ETF上椭圆→圆柱→腰线、美股基线→走势→落点、消息池外环→内环→刻度→中心点、设置齿轮转半格并描出），总时长 0.6–0.9s，用一条缓和曲线，实心点睛只做一次 pop/pulse；不要整图标 `scale(1.08)`、不要按下回弹、不要每次切页延迟重描。

## 4. 关键帧

### 4.1 布局/面板

| 名称 | 内容 | 备注 |
| --- | --- | --- |
| `hatch-dock-icon-reveal` | `0%{opacity:0;transform:translateX(-12px)} → 100%{opacity:1;transform:none}` | Dock `[data-reveal-active=true]` 时每项 `.18s ease-out both`，`--i*n*30ms` 延迟（0/30/60…；底部设置项330ms）；仅首开，不随切页重播 |
| `hatch-pane-enter-from-right` / `exit-to-right` | `translateX(20px)→0` / `0→20px` | 路由面板切页 |
| `hatch-pane-scale-in` / `scale-out` | `scale(.985)→1` / `1→.985` | 面板缩放 |
| `hatch-pane-view-transition-fade-in/out`、`hatch-full-page-shell-fade-in/out` | `opacity 0↔1` | 全页壳层 |
| `hatch-mobile-push-old-out` | `opacity 1→0; translateX 0→-50%` | 移动端推入（旧页） |
| `hatch-mobile-push-new-in` | `translateX(100%)→0` | 移动端推入（新页） |
| `hatch-mobile-pop-old-out` | `translateX(0)→100%` | 移动端返回（旧页） |
| `hatch-mobile-pop-new-in` | `opacity 0→1; translateX(-50%)→0` | 移动端返回（新页） |
| `hatch-view-transition-group-still` | 恒等（`opacity:1; translate:0`） | 锁定某组不参与过渡 |
| `hatch-route-header-title-shrink` | `to{transform:scale(.70588)}` | 应用路由页头标题 34px→24px；`animation-timeline:scroll()`、`animation-range:0 64px`、linear both |
| `hatch-route-header-bg-reveal` | `to{opacity:1}` | 页头背景层从透明到 `bg-bg-primary`（同一个滚动时间线） |
| `hatch-route-header-description-fade` | `to{opacity:0}` | 页头大描述段滚动后淡出（同一个滚动时间线） |

（三条页头滚动动画包在 `@supports (animation-timeline: scroll())` 里，滚动容器是最近的可滚动祖先；不支持时站点用 JS 在滚动后把背景层写成 `opacity:1`。）

### 4.2 抽屉 / 底部弹层（移动端 Sheet，实测类名）

| 场景 | 规则 |
| --- | --- |
| 左抽屉「旁聊」进场 | `slide-in-from-left`：`translateX(-100%) → 0`，`animate-in`，`duration-500`，`ease-in-out` |
| 左抽屉退场 | `slide-out-to-left`：`0 → translateX(-100%)`，`duration-300`，`ease-in-out`（同时 `fade-out-0`） |
| 底部弹层进场/退场 | `slide-in-from-bottom`（`translateY(100%) → 0`，500ms）/ `slide-out-to-bottom`（300ms），同样 `ease-in-out` |
| 遮罩 | `sheet-overlay`：`fade-in-0` / `fade-out-0`，走 `.animate-in` 的默认时长 `.15s`、`ease` |
| 实现细节 | `animate-in{animation:enter var(--tw-animation-duration,var(--tw-duration,.15s)) var(--tw-ease,ease) ...}`；`@keyframes enter{0%{opacity:var(--tw-enter-opacity,1);transform:translate3d(var(--tw-enter-translate-x,0),var(--tw-enter-translate-y,0),0) ...}}`；`@keyframes exit{to{...}}`；元素上带 `motion-reduce:animate-none motion-reduce:transition-none` |
| 实测计算值 | 弹层 `animation: enter .5s cubic-bezier(.4,0,.2,1)`（= `duration-500 ease-in-out`），关闭 `duration-300`；遮罩 `enter .15s`；弹层 `max-h` 80vh（旁聊选项/消息菜单）/ 85vh（设置） |
| 弹层内折叠区 | Radix Collapsible 高度过渡，`data-slot=collapsible-content` 的行内 `transition-duration` 由 JS 写入 |
| 弹层子页切换 | 设置、旁聊选项等主体是双页结构：子页 `transform:translateX(100%); opacity:0`，切页时容器 `transition-transform duration-300 ease-in-out` |
| DropdownMenu 浮层（对话更多操作） | `data-[state=open]:animate-in fade-in-0 zoom-in-95`，`data-[state=closed]:animate-out fade-out-0 zoom-out-95`，`data-[side=bottom]:slide-in-from-top-2`（其他三向同理，位移 8px），`origin: var(--radix-dropdown-menu-content-transform-origin)`，`ease-[cubic-bezier(0.175,0.885,0.32,1.275)]`；实测 `enter .15s cubic-bezier(.175,.885,.32,1.275)`，`closed` 直接 `hidden` |

### 4.3 引导 / 反馈 / 杂项

| 名称 | 用途 |
| --- | --- |
| `hatch-onboarding-background-fade-out` | 背景 `opacity 1 → 35% 时 .96 → 0` |
| `hatch-onboarding-composer-old` | 旧输入框 `opacity 1 → 48% 时 .98 → 0` |
| `hatch-onboarding-composer-new` | 新输入框 `0 → 38% 时 0 → 1`（交叉淡入） |
| `hatch-onboarding-root-fade-in` / `-hide` | 引导根节点：`0 → 30% 时 0 → 1` |
| `hatch-reply-flash` | 定位到被回复消息时闪一下 |
| `hatch-dot-pulse`、`pulse-light`、`pulse-medium`、`pulse-strong` | 脉动/呼吸点（骨架屏用 `animate-pulse-light`） |
| `avatar-ring-pulse` | 头像光环：`0%,100%{transform:scale(1)} 50%{transform:scale(1.06)}` |
| `shimmer`、`shimmerSweep` | 加载/扫光 |
| `hatch-goals-pulse` | 目标页「追踪中」绿点光晕（`.hatch-goals-pulse__halo` 24×24 圆、margin −12、`3.1s linear infinite`）：`0%{opacity:.2; transform:scale(.25); ease-out}` → `45.16%{opacity:.2; scale(1); linear}` → `77.42%{opacity:.2; scale(1); ease-in}` → `to{opacity:0; scale(1)}`；`prefers-reduced-motion:reduce` 时 `animation:none; opacity:.2; transform:scale(1)`。圆点本体 `.hatch-goals-pulse__dot` 6×6、无动画 |
| `hatch-clock-blink`、`hatch-connections-wave`、`hatch-nest-target-flash`、`hatch-md-code-actions-fade-in` | 时钟闪烁、连接波形、嵌套目标闪烁（`.6s ease-in-out forwards`）、代码块操作淡入 |
| `landing-rebus-hold` | 落地页主视觉头像按住蓄力（配合 `@property --landing-rebus-hold`，`.4s linear forwards`） |
| `landing-sticky-mark-enter` | 吸顶品牌标进入 |
| `activity-indicator-fade`、`latexFadeIn`、`lightboxFadeIn/Out`、`phone-call-fade-in`、`phone-call-rule-fade-in`、`ur-sm-fade-in` | 活动指示、公式、灯箱、通话界面 |
| `wiggle`、`avocado-pop`、`avocado-wobble`、`shopping-golden-settle`、`shopping-golden-shimmer` | 彩蛋/小吉祥物/购物金粒 |
| `collapse-up`/`collapse-down`、`enter`/`exit`、`fadeIn`、`gradient`、`spin`、`bounce` | Radix/Tailwind 内置 + 自定义折叠 |

## 5. View Transitions（面板级切换）

- 触发时根节点挂 `[data-hatch-view-transition=...]`，各面板 `view-transition-name`：`hatch-chat`、`hatch-route-panel`、`hatch-content-panel`、`hatch-full-page-shell`、`hatch-dock`。
- 组动画统一：`::view-transition-group(<name>) { animation-duration: .1s; animation-timing-function: cubic-bezier(.15,1,.4,1); overflow: hidden }`；引导流程用 `ease-out .1s`。
- `hatch-full-chat-to-sidebar` / 反向：`hatch-dock` 组 `z-index:2` 且 `animation:.1s linear both hatch-view-transition-group-still`（Dock 不参与变形）。
- 根快照完全不动：`::view-transition-old(root) / new(root) / group(root) { animation: none; mix-blend-mode: normal }`；`group(<name>)` 100ms `cubic-bezier(.15,1,.4,1)`、`overflow:hidden`、`object-fit:none; width/height:100%`。
- 面板本体只做淡入淡出：旧面板 `80ms ease-out` fade-out，新面板 `80ms cubic-bezier(.15,1,.4,1)` fade-in；没有整页左右滑动、没有整页缩放。
- 路由提交前预取：Dock 项 `onMouseEnter / onFocus` 调用路由预取；`startViewTransition` 回调里 `flushSync` 同步提交 React DOM。移动端或 `prefers-reduced-motion` 命中时直接跳过动画同步更新。
- 跨文档多页应用不要套整页 `::view-transition-old/new(root)` 位移/缩放（要等新文档加载 + 整页截图，容易掉帧）；保持 Dock/顶栏静止，只让内容区 80–90ms 纯 opacity 淡入，并在悬停/聚焦时预取目标路由。

## 6. 落地页动效（GSAP ScrollTrigger）

滚动揭示（由 `FeatureReveal` 组件统一控制，仅桌面且不减弱动效时启用）：

```
媒体条件：(min-width: 48rem) and (prefers-reduced-motion: no-preference)
视觉块：  gsap.fromTo(el, {scale:.9, y:40, transformOrigin:"center center"}, {scale:1, y:0, ease:"none",
          scrollTrigger:{trigger, start:"top 90%", end:"center 65%", scrub:.3, invalidateOnRefresh:true}})
文字块：  gsap.fromTo(el, {opacity:0}, {opacity:1, ease:"none", scrollTrigger:{...同上}})
```

即：滚动进度直接驱动（scrub 0.3s 阻尼），块从 0.9 缩放到 1、上移 40px 归位，同时文字由 0 淡入。

其它落地页动效：

- 吸顶头部背景 `.landing-sticky-header-bg{background:var(--bg-primary)}`，用 `animation-timeline: scroll()` 驱动显现；不支持时降级为 `opacity:.98`。
- 主题区块切换（深色视频段）时：`background-color,border-color,color,fill,stroke` 过渡 `.5s ease-in-out`（仅 `prefers-reduced-motion: no-preference`）。
- 主标题“动词轮播”（Rebus headline）配置：
  `mainPhraseHoldSeconds 3.25`、`holdSeconds 2.5`、`exitSeconds .15`、`exitDelaySeconds 0`、`enterSeconds .2`、`enterDelaySeconds .15`、`wordDelaySeconds .03`、`exitEase [.75,0,1,1]`、`enterEase [0,0,.25,1]`、`travelRatio .3`。
  单词退场：`opacity 1→0` 且 `translateY(-1em×travelRatio×progress)`；进场：`opacity 0→1` 且 `translateY(travel×(1-progress))`；逐词延迟 30ms。CSS 兜底 `--landing-rebus-phrase-travel-ratio:.24`。
- 主视觉头像槽：`width: 1.073em`、左右留白 `.192em`/`.032em`，`border:.5px solid var(--black-a75)`，hover 换图 `transition: opacity .2s`。

## 7. 减弱动效与性能约定

- 所有 JS 动效先查 `prefers-reduced-motion: reduce`，命中则不注册。
- CSS 侧：Dock 显现动画在 `prefers-reduced-motion:reduce` 下 `animation:none`；折叠、头像位移、按钮缩放等用 `motion-safe:` 前缀，并配 `motion-reduce:transition-none` / `motion-reduce:animate-none`。
- 只动 `opacity / scale / translate / transform / background-color / color / grid-template-rows / width`，不动 `top/left/height`。
- 动画元素加 `will-change` 的场景极少（仅悬浮层/拖拽），不要滥加。
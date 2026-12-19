# 移动端路由页与二级弹层（390×844 实测）

> **证据等级**：A+B（2026-12-15/16 Chromium 390×844 设备模拟，累计 50+ 份 DOM/样式快照，非独立页面数）+ D（未逐页复测的深色二级界面与安全区换算）。深色为真 Chrome 强制 `.dark` 复测关键代表界面；不是真机，焦点/减弱动效运行时未逐页验证。见 [`evidence.md`](evidence.md)、[`coverage.md`](coverage.md)。

数据来源：2026-12-15/16，Windows 本机 Chrome 登录态 + DevTools 设备模拟（390×844、dpr 2、触屏）抓取 /feed、/ideas、/goals、/library/artifacts 四个路由页与首批 5 个浮层，随后 2026-12-16 用真 Chrome 注入脚本继续抓取设置 11 个二级子页、文件库全视图与空间详情、空间菜单、目标/动态/点子二级弹层共 50+ 份实时 DOM（`getBoundingClientRect`/`getComputedStyle`，深浅色两轮），关键帧取自线上 CSS 分包（`2m8dosk9fx5kc.css`、`3w2g2f4xp314t.css`）。数值为无刘海、无安全区状态；深色在真 Chrome 页面切 `.dark` 直接量测。

## 1. 路由页共同骨架（动态 / 点子 / 目标 / 文件库）

```
滚动区   overflow-y-auto overscroll-y-contain
        路由页底部留白 pb-[calc(var(--hatch-tab-bar-height,66px)+env(safe-area-inset-bottom,0px))] md:pb-0
└ div.flex.flex-col.relative.grow-1
  ├ div.shrink-0                       ← 顶部 32px 占位（aria-hidden style="height:32px"）
  ├ header.sticky.top-0.z-20.shrink-0  ← 页头，高 60（y=32..92）
  │ ├ .hatch-route-header-bg           ← 绝对铺满，border-b bg-bg-primary(#fcfcfc)，初始 opacity 0
  │ └ .relative.h-full.px-4            ← 实测 padding 0 16
  │   └ .flex.h-full.items-center.justify-between.gap-3.mx-auto.max-w-[768px]   ← 空间页是 max-w-6xl(1152)
  │     ├ .hatch-route-header-title.min-w-0.flex-1.origin-left.will-change-transform → h1
  │     └ .flex.shrink-0.items-center.gap-2 → 右侧按钮组
  └ 内容区（各页不同，见下）
```

| 项 | 规格（实测@390） |
| --- | --- |
| 顶部占位 + 页头 | 32 + 60；标题垂直中心 y≈60 |
| 标题 | `h1.text-lg-title-3-emphasized`：34/40、600、`#111112`；x=16 |
| 标题容器 | `origin-left will-change-transform`；滚动时缩到 0.70588（34→24px），见 §8 |
| 右侧圆钮 | 36×36、y=44、x=338；圆底 `rgba(0,0,0,.05)`（`fill-secondary`）；图标 svg 21×21；`gap-2`（8）排列 |
| 各页右侧按钮 | /feed：「编辑动态版块指示」；/goals：「目标选项」；/ideas：无；/library：「空间选项」+「创建空间」（蓝色实心） |
| 内容列 | `mx-auto w-full`，/feed /ideas /goals 是 `max-w-[768px]`，/library 是 `max-w-6xl`(1152) |

页头滚动联动（`@supports (animation-timeline: scroll())` 时启用，见 `motion.md` §4）：

- 标题：`hatch-route-header-title-shrink` → `to{transform:scale(.70588)}`
- 背景层：`hatch-route-header-bg-reveal` → `to{opacity:1}`（不支持滚动时间线时由 JS 在滚动后写 opacity 1）
- 描述：`hatch-route-header-description-fade` → `to{opacity:0}`
- 三者 `linear both; animation-timeline: scroll(); animation-range: 0 64px`（滚 64px 走完）。

## 2. /feed 动态

| 层 | 类 / 规格（实测） |
| --- | --- |
| 滚动容器 | `main > div.flex.flex-col.overflow-hidden.relative.z-0.overflow-y-auto.overscroll-y-contain.min-h-0.flex-1` |
| 外边距 | `div.px-4.pt-2` → `mx-auto.flex.w-full.max-w-[768px].flex-col` → `@container.flex.flex-col.pt-2.pb-8` |
| 列表 | `div[role=log][aria-label="动态更新内容版本"].flex.flex-col`；实测 28 条 |
| `article` | `-mx-4 flex flex-col px-4 pt-4 pb-2`：实测 w390、padding 16/16/8；首条 y108 高≈403，第二条 y≈511 高≈394（无行间距，靠 pt-4 分隔） |
| 行 | `relative flex w-full items-start gap-3`（gap 12） |
| 图标盒 | `relative flex size-10 shrink-0 items-center justify-center`：40×40，x16、y124（移动端在文档流内；桌面才 `md:absolute md:top-0 md:end-full md:me-3` 挂到行左外侧） |
| 主列 | `flex min-w-0 flex-1 flex-col`；头行 `flex items-start gap-1` |
| 标题 | `h2.text-title-3-medium.text-text-primary`：18/26、500；实测 x68、宽 244、两行高 52 |
| 右侧组 | `text-text-secondary -my-2 ms-auto -me-2 flex shrink-0 items-center gap-1`：时间 `time.text-footnote`（13/18、`#00040996`）；「动态单元选项」36×36 圆钮（x346、y116，svg 16×16） |
| 正文 | `.prose.prose-feed-unit.text-text-primary`：16/22；内层 `.ur-sm.space-y-4`（段距 16）；`<p>` 归零外边距；链接 `text-text-primary-link`（`#0064d4`）+ `no-underline` |
| 媒体区 | `peer pt-2.5 empty:hidden`（上 10）；卡片 `relative me-auto overflow-hidden rounded-12 outline-[0.5px] -outline-offset-[0.5px] outline-media-protection-border`（即 0.5px 内描边 `rgba(0,0,0,.1)`）；实测图卡 302×170；图片按钮 `block h-full w-full cursor-pointer`，`aria-label="全屏查看图片"` |
| 分隔线 | `mt-2 h-px peer-empty:mt-1`（1px；`fill-divider` 量级） |
| 底部动作栏 | `flex items-center justify-between pt-0.5 pb-1`，实测高 46 |
| 「大爱」钮 | `hover:bg-fill-secondary flex cursor-pointer items-center justify-center rounded-full p-2 -ms-2 text-text-primary`：40×40、pad 8、svg 18×18 |
| 动作钮 | `flex cursor-pointer items-center justify-center rounded-full p-2 text-text-primary text-footnote-medium gap-2 ps-2 pe-3`：高 40、pad 8/12/8/8、文字 13/18 500；文案如「讨论」「立即开始」 |

## 3. /ideas 点子

| 层 | 类 / 规格（实测） |
| --- | --- |
| 页头下描述 | `div.shrink-0.pb-6.px-4` 包 `p.hatch-route-header-description.text-title-3.text-text-primary`（18/26、400）；移动端该段为空，只留 `span[aria-hidden].block.h-lh` 占 26px，外层总高 50（26+pb24） |
| 外边距 | `div.px-4.pb-8` → `@container/ideas mx-auto flex w-full max-w-[768px] flex-col gap-8 pt-2`（gap 32、上 8） |
| 分组 | 6 个 section；首组 `aria-label="精选点子"`；其余分组头包在 `div.min-w-0.overflow-hidden.pb-2`（pb8、总高 34）里，`h2.text-title-3-emphasized` 18/26、600 |
| 列表 | `role=list > div[role=listitem].h-full` |
| 行 | `group hover:bg-fill-secondary rounded-16 relative -mx-3 flex h-full items-start gap-3 px-3 py-3 transition-colors`：实测 x4、w382（−12 外扩）、pad 12、radius 16、gap 12、高 128 |
| 行首图标 | `span.relative.flex.size-11.shrink-0.items-center.justify-center`：44×44（img `size-11 object-contain`） |
| 文字主按钮 | `rounded-16 focus-visible:ring-hatch-accent/40 flex min-w-0 flex-1 cursor-pointer flex-col gap-0.5 text-start after:absolute after:inset-0`：x72、w266、gap 2；`::after` 铺满整行使整行可点 |
| 标题 | `h3.text-text-primary.text-body-medium.line-clamp-4.text-pretty`：16/22、500 |
| 描述 | `p.text-text-secondary.text-subheadline.line-clamp-4.text-pretty`：14/20、400、`#00040996` |
| 行尾「更多选项」 | `div.relative.z-10.flex.shrink-0.items-center > span > button[data-slot=dropdown-menu-trigger]`（aria「XX的更多选项」）：24×24 圆钮、透明底、svg 15×15 |

## 4. /goals 目标

页面不在 `<main>` 里：`div.relative.flex.min-h-0.flex-1.flex-col.overflow-hidden > div.flex.min-h-0.flex-1.flex-col[data-pel-impression="goals_page_impression"] > 滚动 div`（底部留白 `calc(66px+safe)`，实测 padding-bottom 66，桌面 `md:pb-0`）。

- 页头同 §1（标题「目标」，右侧「目标选项」36×36 圆钮）。
- 内容：`div.px-4.pb-8` → `mx-auto max-w-[768px] flex flex-col gap-8 pt-2`；两块：追踪 section（y100 高≈486）+ 创建目标 section（y618 高≈382）。

**追踪区**

| 元素 | 规格（实测） |
| --- | --- |
| 标题行 | `flex items-center gap-3 py-2.5 text-text-success`：pad 10/0、高 46、色 `rgb(0,130,0)`（`--green-650`） |
| 脉动点 | 24×24 槽位内 `.hatch-goals-pulse`（6×6、inline-block、relative）；`__dot` 6×6 圆 `background:currentColor`（#008200）；`__halo` 24×24 圆、`margin:-12px`、`transform:scale(.25)`、`animation: 3.1s linear infinite hatch-goals-pulse` |
| 标题 | `h2.text-title-3-emphasized` 18/26、600、绿色，x=52 |
| 目标行 | `group/goal-row rounded-12 relative -mx-2 flex gap-3 px-2 py-2.5 hover:bg-fill-secondary active:bg-fill-secondary-elevated items-start`：实测 x8、w374、pad 10/8、gap 12、radius 12、高 88 |
| 复选框 | `button[role=checkbox]`（aria「把XX标记为已完成」）`group/goal-check rounded-6 size-6`：24×24、radius 6、透明底、内 2 个 svg 24×24（常态空框 / hover 勾，靠 `group-hover/goal-check:opacity-0/100` 切换） |
| 文字钮 | `rounded-12 flex min-w-0 flex-1 cursor-pointer flex-col gap-0.5 py-0.5 text-start after:absolute after:inset-0` |
| 标题/描述 | 标题 `span[data-slot=text] text-body-medium text-text-primary truncate` 16/22、500；描述 `text-subheadline text-text-secondary line-clamp-2` 14/20、400 |
| 行尾「目标选项」 | 24×24 圆钮、svg 15×15、上边距 2；桌面 `md:opacity-0` 悬停才显，移动端常显 |

**创建目标区**

- 标题行同追踪区标题行（h2 18/26 600、无脉动点）。
- `div[role=group][aria-label="目标类别"]`：7 个 `button`，`rounded-12 hover:bg-fill-secondary active:bg-fill-secondary-elevated -mx-2 flex items-center gap-3 px-2 py-3`：实测 374×48、pad 12/8、gap 12、radius 12。
  - 左图标盒 24×24（svg `text-text-secondary`）
  - 文字 `span[data-slot=text] text-body-medium text-text-primary` 16/22、500、flex-1
  - 右 chevron 盒 20×20、svg `text-text-tertiary`（`rgba(0,7,17,.37)`）
- 类别（顺序）：健康、人际关系、金融、职业、兴趣、效率提升、其他。

## 5. /library/artifacts 空间（文件库）

| 元素 | 规格（实测） |
| --- | --- |
| 页头行 | `max-w-6xl`（1152）而非 768；窄屏下 `h1` 隐藏（`hidden @library-wide/library-shell:block`） |
| 标题即下拉 | `button[data-slot=dropdown-menu-trigger]`：`text-lg-title-3-emphasized flex min-w-0 items-center gap-1`，34/40、600；实测 x16、y42、w96、h40；右侧 chevron 盒 24×24（svg 18×18、`rgba(0,4,9,.59)`） |
| 右侧按钮 | 「空间选项」36×36 圆钮（x290、y44、`bg rgba(0,0,0,.05)`）；「创建空间」36×36 圆钮（x338、y44、`bg-hatch-accent-solid-action` = `#0064d4`、白图标 svg 21×21，桌面才展开成带文字按钮） |
| 滚动区 | 底部 `pb-10`（40） |
| 内容 | `div.px-4.pt-2` → `mx-auto flex w-full max-w-6xl flex-col gap-6`（gap 24） |
| 分组头 | `group flex w-full items-center justify-between text-start mb-2 min-h-10 pb-2`：实测 358×40（pb8+mb8）；`h3.text-title-3-emphasized` 18/26、600（「最近」） |
| 网格 | `grid grid-cols-[repeat(auto-fill,minmax(min(100%,240px),1fr))] gap-5`：gap 20；390 下 1 列 358 |
| 卡片外框 | `bg-fill-primary squircle-16 border border-fill-divider relative flex w-full flex-col overflow-hidden`：白底、1px `rgba(0,0,0,.1)`；实测整卡 358×289.5、y148 |
| 卡片圆角 | `squircle-16`：支持 `corner-shape:superellipse(1.39)` 时 `border-radius: calc(16px × 1.24418) = 19.9px`，否则 16px |
| 预览区 | `aspect-[16/10] bg-fill-secondary relative w-full overflow-hidden`：实测 356×222.5（在 1px 边框内），底 `#f3f4f5` |
| 悬停遮罩 | `squircle-16 pointer-events-none absolute inset-0 transition-colors group-hover:bg-fill-secondary-elevated-hover/50` |
| 信息条 | `border-t border-fill-divider flex items-center gap-2 px-3 py-2.5 h-[65px]`：实测 356×65、pad 10/12、gap 8、上边框 1px |
| 信息条图标 | `img.size-[44px].shrink-0.object-contain`：44×44（x29） |
| 信息条文字 | 列 `flex min-w-0 flex-1 flex-col gap-0.5 group-focus-within:pe-9 group-hover:pe-9`（hover 让出右侧 36px 给「更多」）：标题 `text-footnote-emphasized` 13/18、600；副标 `text-caption-1 text-text-secondary` 12/16、400，格式「空间·11h 前」 |
| 整卡点击层 | `button[type=button]`：`absolute inset-0 squircle-16 cursor-pointer focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-hatch-accent/40` |
| 「更多选项」 | 容器 `absolute end-2 bottom-0 flex items-center h-[65px] opacity-0 group-focus-within:opacity-100 group-hover:opacity-100`；钮 28×28 圆钮、svg 15×15、`data-slot=sheet-trigger` |

## 6. 二级弹层与菜单（5 个）

### 6.1 底部弹层通用（Radix Sheet）

`[role=dialog][data-slot=sheet-content]`：

```
fixed z-50 flex flex-col shadow-blur-elevation-03 skeleton-surface-elevated
bg-bg-primary(#fcfcfc) rounded-t-24
inset-x-[max(env(safe-area-inset-left),env(safe-area-inset-right))] bottom-[env(keyboard-inset-height,0px)]
data-[state=open]:animate-in data-[state=open]:slide-in-from-bottom data-[state=open]:duration-500
data-[state=closed]:animate-out data-[state=closed]:slide-out-to-bottom data-[state=closed]:duration-300
transition ease-in-out motion-reduce:animate-none motion-reduce:transition-none
```

- 遮罩 `data-slot=sheet-overlay`：`fixed inset-0 z-50 bg-fill-blur-ultrathin`（实测 `rgba(255,255,255,.42)`），`animate-in fade-in-0`，实测 150ms。
- 拖拽把手 `data-slot=sheet-drag-handle`：`flex justify-center pt-3 pb-1`（高 20），条 `h-1 w-12 rounded-full bg-fill-tertiary`（48×4）。
- 标题 `h2[data-slot=sheet-title]`：`text-body-emphasized` 16/22、600，多数为 `sr-only` 只作可访问名。
- 高度上限：带列表/菜单的用 `max-h-[80vh]`（实测 675.2 = 844×0.8）；设置用 `max-h-[85vh]`（717.4）；邀请按内容自适应（593.4）。
- 层级：遮罩与弹层都在 z-50，弹层在遮罩之后渲染。

各弹层的差异：

### 6.2 邀请好友

实测 390×593.4、y=250.6；`gap-0 px-0 pt-5 pb-8`（padding 20 0 32）。

```
把手（20）
└ div.w-full > div.flex.w-full.flex-col.items-center.gap-4   ← gap 16
  ├ div.flex.w-full.flex-col.gap-2.5                          ← 上半：gap 10
  │ ├ div.flex.w-full.justify-center > div.aspect-video.w-full  ← 主视觉槽 390×219（内容 204×120 居中）
  │ └ div.flex.flex-col.gap-0.5.px-6.text-start               ← 文案 x24、w342
  │   ├ h2.text-body-status-medium「邀请好友」                  ← 17/22、500
  │   └ p.text-subheadline 说明文字                             ← 14/20、400、高 60（3 行）
  └ div.flex.w-full.flex-col.gap-4.px-5                       ← 下半：gap 16、x20、w350
    ├ div.flex.w-full.flex-col.gap-3                          ← 码 + 主按钮，gap 12
    │ ├ div.bg-fill-secondary-elevated.rounded-12.h-11.px-3.75  ← 350×44、px15
    │ │ └ span.text-body-status-medium.text-center.tracking-wider ← 17/22、500、letter-spacing .05em
    │ │   + canvas[role=button][aria-label=显示邀请码] 绝对铺满（刮刮卡涂层，cursor:none；涂完移除）
    │ └ button 主行动钮「复制推荐链接」
    └ div.inset-ring-fill-divider.rounded-20.min-h-17.5.py-4.ps-3.pe-4  ← 统计卡 350×70
      ├ img 36×36（金币）
      └ div.min-w-0.flex-1.ps-1：标题 text-hatch-invite-reward-title（15/20、500）+ 副标 text-footnote（13/18、400、text-secondary）
```

主行动钮类名：`inline-flex items-center justify-center gap-0.5 rounded-full w-full text-body-status-medium bg-hatch-accent-solid-action text-text-white h-12.5 py-3.5 ps-2.5 pe-3.5 enabled:hover:brightness-95 enabled:active:brightness-90`；实测 350×50、背景 `rgb(0,100,212)`、文字 17/22 500、白。

统计卡：`inset-ring-fill-divider` = 内描边 1px `rgba(0,0,0,.1)`；`min-h-17.5` = 70px。

### 6.3 设置

实测 390×711、y=133；`flex flex-col gap-0 px-0 pb-8`、`max-h-[85vh]`。

| 区块 | 规格（实测） |
| --- | --- |
| 把手 | 20（同通用） |
| 头部 | `div[data-slot=sheet-header].flex.flex-col.gap-1.5.p-4.ps-7.pe-4`：390×54；内层 `min-h-0 min-w-0 flex items-center gap-x-2 gap-y-2`；`h2[data-slot=sheet-title].text-body-emphasized.flex-1.truncate` 16/22、600；文字 x=28 |
| 主体 | `flex flex-col overflow-hidden relative z-0 overflow-y-auto overscroll-y-contain min-h-0 flex-1 px-4 pb-4` |
| 子页容器 | `w-full transition-transform duration-300 ease-in-out translate-x-0`（进入二级页时整页左滑 300ms） |
| 列表 | `space-y-1 pt-1`（行距 4，步长 48） |
| 列表单元 | `data-slot=list-cell`，`role=button tabindex=0`：`box-border flex min-w-0 items-center min-h-[44px] rounded-12 px-3 py-2 cursor-pointer hover:bg-fill-secondary-elevated`；实测 358×44、pad 8/12、radius 12 |
| 左侧图标 | `data-slot=list-cell-addon-start`：`flex items-center self-center pe-2`（24+8 占位 32）；内 span 24×24、svg 18×18、`text-text-primary` |
| 文字 | `text-body-medium text-text-primary`：16/22、500、x=60 |
| 右 chevron | `flex items-center self-center ps-2`；内 span 18×18、svg 14×14、`text-text-tertiary`（`rgba(0,7,17,.37)`） |
| 分隔线 | `mx-3 my-2 h-px bg-black/[0.04]`：实测 x28、w334、1px，位于「法律信息」与「退出」之间 |
| 「退出」项 | 与普通项同规格，文字仍是 `text-text-primary`，不标红 |

12 项顺序：通用、浏览器、连接器、钱包、安全凭证存储库、权限、消息渠道、设备、数据控制、帮助与支持、法律信息、——分隔线——、退出。

### 6.4 旁聊选项（短弹层）

实测 390×98、y=746；`flex flex-col gap-4 rounded-t-24 max-h-[80vh]`，padding 0。

- 把手 20 → 标题 sr-only「旁聊选项」→ 主体 `data-slot=dropdown-menu-sheet-body.grid.min-h-0.overflow-x-hidden.overflow-y-auto.overscroll-contain`，内 `flex flex-col gap-1 px-4 pb-4`。
- 唯一项 `button[data-slot=sheet-close]`：`rounded-12 flex w-full cursor-pointer items-center gap-2 px-4 py-3 text-start transition-colors hover:bg-fill-secondary-elevated`：实测 358×46、pad 12/16、radius 12、gap 8；左图标盒 20×20、文字 `span.text-body` 16/22、400、x=60。
- 主体是「网格双页」：当前页 + 隐藏的二级页（`grid-area:content; opacity:0; display:none; transform:translateX(100%)`），点「显示已归档的聊天」时切到二级页（`transform .3s` 横滑）。
- 同一组件被「更多对话操作」复用，只是行内容换成菜单项。

### 6.5 对话「更多对话操作」（Radix DropdownMenu 浮层）

实测 224×156、x22.5、y138（贴行尾按钮下方）。`[role=menu][data-slot=dropdown-menu-content]`：

```
bg-fill-blur-thick(实测 rgba(255,255,255,.76)) backdrop-blur-elevation-03 text-text-primary
data-[state=open]:animate-in data-[state=closed]:animate-out fade-in-0/out-0 zoom-in-95/zoom-out-95
data-[side=bottom]:slide-in-from-top-2 等四向 8px 位移
origin-(--radix-dropdown-menu-content-transform-origin)
shadow-blur-elevation-03 rounded-16 p-1.5 min-w-56(224) max-h-(--radix-available-height) overflow-y-auto overscroll-contain
ease-[cubic-bezier(0.175,0.885,0.32,1.275)]
```

实测动画：`enter 150ms cubic-bezier(.175,.885,.32,1.275)`（带回弹的弹簧曲线），从触发点缩放 95%→100% 并淡入。

| 元素 | 规格（实测） |
| --- | --- |
| 菜单项 | `role=menuitem[data-slot=dropdown-menu-item]`：`relative flex select-none items-center gap-0.5 rounded-12 px-2 py-1.5 focus:bg-fill-secondary-elevated hover:bg-fill-secondary-elevated`；实测 212×36、pad 6/8、radius 12，4 项连续排（无 gap） |
| 图标盒 | `m-0.5 flex w-5 shrink-0 items-center justify-center`：20×20（外带 2px 外边距），svg 15×15 |
| 文本 | 外层 `flex flex-1 flex-col px-1 py-0.5`，`div.text-subheadline`：14/20、400；x=67 |
| 4 项 | 置顶（图钉）、重命名（铅笔）、归档（归档盒）、删除（垃圾桶，色 `rgb(192,31,55)` = `#c01f37`） |

### 6.6 消息「更多选项」（底部弹层菜单）

实测 390×263.5、y=580.5；`flex flex-col gap-4 rounded-t-24 max-h-[80vh]`，padding 0；把手 20 + 标题 sr-only「菜单」+ 主体 `dropdown-menu-sheet-body`（同 §6.4）。

| 区块 | 规格（实测） |
| --- | --- |
| 内容列 | `flex flex-col gap-1 px-4 pb-4` → 内层 div w358 |
| 时间戳 | `div.text-caption-2.text-text-secondary.px-2.pt-1.5.pb-2`：358×27、11/13、400、`#00040996`，文案如「12月15日22:41」 |
| 快捷心情组 | `div[role=group][aria-label="快捷心情"].flex.flex-wrap.items-center.justify-between.gap-0.5.px-1.pt-0.5.pb-1`：358×34 |
| 表情钮 ×6 | 顺序 👍 ❤️ 😂 😮 😢 🙏；各 `size-7 rounded-full flex items-center justify-center text-[20px] hover:scale-125 transition-transform select-none`：28×28、字 20px、无底色；x=20 起步、间距 ≈25 |
| 「更多心情」 | 28×28 圆钮、`bg-fill-secondary`（实测 `rgba(0,0,0,.05)`）、svg 15×15、`data-slot=popover-trigger`（展开完整表情面板） |
| 分隔线 | `div[role=separator].mx-2.my-1.5.h-[0.5px].bg-fill-divider`：实测 342×1、x24 |
| 动作项 ×3 | 与 §6.4 的 46px 行同规格：358×46、radius 12、pad 12/16、gap 8、hover `fill-secondary-elevated`；左图标盒 20×20（svg 15×15）、右 `span.text-body` 16/22 400；文案：回复、复制、共享页面 |

## 7. 尺寸速查（390×844）

| 元素 | 数值 |
| --- | --- |
| 路由页顶占位 / 页头高 | 32 / 60 |
| 路由页标题 | 34/40、600；滚动后缩到 24px（×0.70588，滚 64px 走完） |
| 页头右侧圆钮 | 36×36（y=44、x=338），svg 21 |
| 内容列 | 768（空间 1152）；左右贴边 16 |
| 动态 article | 外边距 −16、pad 16/16/8；行 gap 12；图标 40；标题 18/26 500；时间 13/18 |
| 动态图卡 | rounded-12、0.5px 内描边；动作栏高 46；按钮高 40、svg 18 |
| 点子行 | −12 外扩、pad 12、radius 16、gap 12、高 128；图标 44；标题 16/22 500；描述 14/20；更多钮 24（svg 15） |
| 目标行 | −8 外扩、pad 10/8、radius 12、gap 12、高 88；复选 24（radius 6）；标题 16/22 500；描述 14/20；更多钮 24 |
| 目标追踪标题行 | 高 46、绿 `#008200`；点 6、光晕 24、周期 3.1s |
| 目标类别行 | 374×48、pad 12/8、gap 12、radius 12；图标 24；chevron 20 |
| 资源库网格 | gap 20；列宽 minmax(240px,1fr) 自适应 |
| 资源库卡片 | 外框 358×289.5、squircle 19.9（上限）、边框 1px `rgba(0,0,0,.1)`；预览 16:10；信息条高 65、pad 10/12；图标 44；标题 13/18 600；副标 12/16；更多钮 28（svg 15） |
| 底部弹层 | 顶圆角 24、底 `#fcfcfc`、把手 48×4（区高 20）、max-h 80vh/85vh、开 500ms/关 300ms `ease-in-out` |
| 弹层菜单行 | 358×46、radius 12、pad 12/16、gap 8、图标盒 20（svg 15）、文字 16/22 400 |
| 表情钮 | 28×28、字 20px、hover `scale(1.25)` |
| 设置行 | 358×44、radius 12、pad 8/12；图标盒 24（svg 18）、行距 4；文字 16/22 500；chevron 盒 18（svg 14） |
| 设置头 | 高 54、pad 16/16/16/28、标题 16/22 600 |
| 下拉菜单 | 最小宽 224、radius 16、pad 6；项高 36、radius 12、pad 6/8、图标盒 20（svg 15）、文字 14/20 400 |
| 邀请主按钮 | 350×50、radius full、`#0064d4`、17/22 500；码条 350×44 radius 12 px15；统计卡 350×70 radius 20（内描边 1px），金币 36 |

## 8. 动效要点（完整参数见 `motion.md`）

- 页头：滚动时间线驱动（`animation-timeline:scroll()`，`animation-range:0 64px`，linear）：标题 `scale→.70588`、背景层 `opacity→1`、描述 `opacity→0`。
- 目标脉动 `.hatch-goals-pulse`：`3.1s linear infinite`；`0%{opacity:.2;scale(.25)}` → `45.16%{opacity:.2;scale(1)}` → `77.42%{opacity:.2;scale(1)}` → `100%{opacity:0;scale(1)}`；`prefers-reduced-motion` 时 `animation:none; opacity:.2; transform:scale(1)`。
- 底部弹层/左抽屉：进场 `translateY(100%)→0`（或 X 方向）500ms `cubic-bezier(.4,0,.2,1)`；退场 300ms 反向；遮罩淡入 150ms。
- 下拉菜单：150ms `cubic-bezier(.175,.885,.32,1.275)`，`opacity 0→1` + `scale .95→1`，四向 8px 位移按 `data-side` 选方向；退场 `zoom-out-95 fade-out-0`。
- 表情钮：`transition-transform` 150ms，hover `scale(1.25)`。
- 资源库卡片：悬停遮罩 `transition-colors` 150ms；「更多选项」`opacity` 淡入（聚焦/hover 显示）；卡片入场无动画。
- 列表行/菜单项/按钮底色：`transition-colors`/`background-color` 150ms `ease-in-out`；按钮按下用 `brightness(.95/.90)`。
- 设置子页切换：容器 `transition-transform duration-300 ease-in-out`，二级页横滑 100%。

## 9. 深色主题实测（2026-12-16，390×844，真实渲染计算值）

方法：把抓到的静态快照根节点 `light` 换成 `dark`、`data-immersive-translate-page-theme="dark"`、`color-scheme:dark`，让站点自带 CSS 的 `.dark` 令牌生效后重新渲染，再用与浅色相同的量测脚本逐元素取 `getComputedStyle`，与浅色 JSON 做逐字段 diff。深色下**尺寸、间距、圆角、字级全部不变**，变的只有颜色/表面。

**9.1 全局令牌（深色实测，完整对照见 `tokens.md`）**

| 项 | 浅色 | 深色 |
| --- | --- | --- |
| 页面底 / 面板底 / 底栏底 `--bg-primary` | `#fcfcfc` | `rgb(24,24,25)` = `#181819` |
| 主文字 / 图标 | `#111112` | `#fff` |
| 次文字、时间戳、chevron、行尾「更多」图标 | `rgba(0,4,9,.59)` | `rgba(242,247,255,.53)` = `#f2f7ff87` |
| 三级（目标类别 chevron） | `rgba(0,7,17,.37)` | `rgba(241,246,255,.38)` = `#f1f6ff61` |
| 分隔线 `--fill-divider`（页头底线/动态分隔/表情菜单分隔/奖励卡内描边） | `#0000001a` | `#ffffff1f` |
| 透明叠加面 `--fill-secondary-elevated`（36px 圆钮底、表情「更多」钮底、邀请码条底） | `rgba(0,0,0,.05)` | `rgba(255,255,255,.12)` |
| 次面 `--fill-secondary`（资源库预览底） | `#f3f4f5` | `#28292b` |
| 三级面 `--fill-tertiary`（弹层把手、邀请码刮层） | `#f3f4f5` | `#525456` |
| 毛玻璃厚 `--fill-blur-thick`（下拉菜单底、输入胶囊底） | `#ffffffc2` | `#383838cc` = `rgba(56,56,56,.8)` |
| 极薄毛玻璃遮罩 `--fill-blur-ultrathin`（弹层 overlay） | `rgba(255,255,255,.42)` | `rgba(255,255,255,.06)` |
| 成功绿（目标追踪点/标题） `--text-success` | `#008200` | `#07b123` |
| 危险红（删除） `--text-destructive` | `#c01f37` | `#fa4758` |
| 正文链接 `--text-primary-link` | `#0064d4` | `#1793ff` |

**9.2 四个路由页的深色差异**

| 元素 | 浅色 | 深色 |
| --- | --- | --- |
| 吸顶页头背景层 `.hatch-route-header-bg`（滚动后） | `#fcfcfc` | `#181819`，底边 `#ffffff1f` |
| 页头 h1 / 资源库「空间」下拉标题 | `#111112` | `#fff`；chevron 转 `rgba(242,247,255,.53)` |
| 页头右侧 36px 圆钮（动态编辑、目标选项、空间选项） | 底 `rgba(0,0,0,.05)`、图标 `#111112` | 底 `rgba(255,255,255,.12)`、图标 `#fff`（即 `--fill-secondary-elevated`） |
| 资源库「创建空间」实心 36px 圆钮 | 底 `#0064d4`、图标白 | 底 `#1793ff`（`--hatch-primary-action-background` 深色值）、图标白 |
| /feed 动态卡（标题/正文/按钮文字） | `#111112` | `#fff`；时间与「更多」`rgba(242,247,255,.53)`；链接 `#1793ff`；媒体卡描边 `0.5px #ffffff1f` |
| /ideas 点子行 | 标题 `#111112`、描述 `rgba(0,4,9,.59)` | 标题 `#fff`、描述 `rgba(242,247,255,.53)`；hover 底 `--fill-secondary` → `#28292b` |
| /goals 目标行 | 标题 `#111112`、描述/「更多」次级灰 | 标题 `#fff`、描述/「更多」`rgba(242,247,255,.53)`；复选框描边（currentColor）随文字 `#fff`；类别 icon 也由次灰变 `rgba(242,247,255,.53)` |
| /goals 追踪标题与脉动点 | `#008200` | `#07b123`（点 6、光晕 24 同色，仍 3.1s） |
| /library 卡片外框 `.squircle` | 底 `#fff`、1px 描边 `rgba(0,0,0,.1)` | 底 `#181819`、1px 描边 `rgba(255,255,255,.06)`（注意是 6%，不是 divider 的 12%） |
| /library 预览区 | 底 `#f3f4f5` | 底 `#28292b` |
| /library 信息条 | 上边框 `rgba(0,0,0,.1)`、标题 `#111112`、副标 `rgba(0,4,9,.59)` | 上边框 `rgba(255,255,255,.06)`、标题 `#fff`、副标 `rgba(242,247,255,.53)` |

**9.3 五个弹层的深色差异**

| 元素 | 浅色 | 深色 |
| --- | --- | --- |
| 弹层遮罩 overlay | `rgba(255,255,255,.42)` | `rgba(255,255,255,.06)` |
| 底部弹层 / 左抽屉底 | `#fcfcfc` | `#181819` |
| 拖拽把手 48×4 | `--fill-tertiary #f3f4f5` | `#525456` |
| 设置标题与 12 行列表文字、图标、chevron | 文字/图标 `#111112`、chevron `rgba(0,7,17,.37)` | 文字/图标 `#fff`、chevron `rgba(241,246,255,.38)`；退出项仍是白不是红 |
| 设置退出前分隔线 | `rgba(0,0,0,.04)` | `rgba(255,255,255,.06)` |
| 邀请：标题/正文/邀请码文字/主按钮文字 | `#111112` / 白 | `#fff` / 白 |
| 邀请码条底（`bg-fill-secondary-elevated`） | `rgba(0,0,0,.05)` | `rgba(255,255,255,.12)` |
| 邀请码刮层 canvas（`bg-fill-tertiary`） | `#f3f4f5` | `#525456`；焦点描边 `--hatch-accent` → `#4b93ff` |
| 邀请主按钮「复制推荐链接」（`bg-hatch-accent-solid-action`） | `#0064d4` | `#0064d4`（深色不变） |
| 邀请统计卡内描边（`inset-ring-fill-divider`） | `rgba(0,0,0,.1)` | `rgba(255,255,255,.12)` |
| 邀请统计卡副标（类里带 `dark:text-text-primary`） | `rgba(0,4,9,.59)` | `#fff`（其它副标仍是次级灰，只有这一处翻白） |
| 旁聊选项行 / 消息菜单行（回复、复制、共享页面） | 文字 `#111112`、图标 `#111112` | 均 `#fff`；hover 底 `--fill-secondary-elevated` → `rgba(255,255,255,.12)` |
| 消息菜单时间戳「12月15日22:41」 | `rgba(0,4,9,.59)` | `rgba(242,247,255,.53)` |
| 消息菜单「更多心情」28 圆钮底 | `rgba(0,0,0,.05)` | `rgba(255,255,255,.12)` |
| 消息菜单分隔线 0.5px | `rgba(0,0,0,.1)` | `rgba(255,255,255,.12)` |
| 对话「更多操作」下拉浮层底（毛玻璃） | `rgba(255,255,255,.76)` | `rgba(56,56,56,.8)` = `#383838cc`；文字 `#fff`；项 hover 底 `rgba(255,255,255,.12)` |
| 下拉菜单「删除」项 | `#c01f37` | `#fa4758`（其余三项白） |

**9.4 移动端主聊天深色（`app-mobile-static.html` 同一方法实测，补充 `mobile.md`）**

- 页面底、底栏底：`#181819`；顶栏右侧毛玻璃圆按钮与输入胶囊底：`rgba(56,56,56,.8)`（`--fill-blur-thick` 深色值），文字白。
- 助手气泡：`rgb(31,31,32)` = `#1f1f20`（`--hatch-agent-bubble-bg` 深色值），文字 `#fff`，圆角 `min(22px,60%)` 不变。
- 用户气泡：默认令牌深色为 `--chat-user-bubble #0074e8`；若登录账号在 `<html>` 上通过内联 `--chat-*` 变量自定义聊天配色，内联样式优先级高于 `.dark`，深色下用户气泡仍显示自定义色。复刻默认深色用 `#0074e8`，不要照抄账号自定义值。
- 桌面端深色实测摘要见 `app-layout.md` §8。

## 10. 设置子页与更多菜单二级页（2026-12-16 第三批实测）

数据来源：Windows 本机真 Chrome 登录态 + DevTools 390×844 响应式，逐页点击抓取 `getBoundingClientRect`/`getComputedStyle`；深色部分在真 Chrome 页面给 `<html>` 加 `.dark` 后直接复测。所有尺寸为无安全区 390×844。

### 10.1 更多菜单（首页底栏「更多」）与设置壳

- 「更多」弹层 `sheet-content`：390×717.4、y126.6（`max-h-[85vh]`），底部 `#fcfcfc`、顶圆角 24、把手 48×4（区高 20）。分组标题 `h3`：13/18、600、次灰，x16；列表行 `div[data-slot=list-cell]`：x16、w358、h44、radius 12、行距 4，文字 16/22、500，x60。
- 底部三行：「创建空间」「报告问题」「设置」，均 x16、w358、h44（实测 y 662.6 / 731.6 / 775.6）。
- 设置根页 `sheet-content`：390×663、y181（内容自适应，上限 85vh）；把手 20；头部 `sheet-header` 54（标题「设置」16/22、600、x28）；本批未再进入子页时快照为 390×663，旧测 390×711 是加过滚动/内容差异，行与头部规格一致。
- 设置子页不新开弹层，而是同一 `sheet-content` 换成子页内容：高度内容自适应、底边贴 844（上限 717.4，y=844-h）。头部高 60（y+20 起）：
  - 返回钮 `button[aria-label=返回]`：28×28、x16、y+36、圆底 `rgba(0,0,0,.05)`（深色 `rgba(255,255,255,.12)`），图标约 16。
  - 标题 `h2`：16/22、600、主字，x52。
  - 「安全凭证存储库」子页 h2 写作「安全凭证存储空间」，其余标题与根页行同名。
- 子页主体：`px-4 pb-4`（x16、w358），区块纵向 `space-y-6`（24）；切子页容器 `transition-transform duration-300 ease-in-out`（整页横滑 300ms）。
- 子页卡片：外层 `bg-fill-secondary-elevated rounded-16 p-1.5`（实测 x16、w358，底 `rgba(0,0,0,.05)`，深色 `rgba(255,255,255,.12)`，内边距 6）；内层 `settings-card-item` / `list-cell`：x22、w346、radius 12、`px-3 py-2`（pad 8/12）；行高 44（单行）/48/52/54（带副标）。
- 子页字号：区块标题 `h2` 14/20、600、次灰、x16、`mb-1.5`（6）；行标题 14/20、400、主字；副标 12/16、400、次灰；右侧箭头/操作 14/20；卡片内分隔线 1px、`mx-3`、浅色 `rgba(0,0,0,.04)`（`bg-black/[0.04]`）/深色 `rgba(255,255,255,.06)`（`dark:bg-white/[0.06]`）。

### 10.2 设置 11 个已抓子页（按根页顺序）

| 子页 | 实测尺寸 | 内容与控件规格（浅色实测） |
| --- | --- | --- |
| 通用 | 390×717.4、y126.6 | ① `Meta 账户` 卡 346×54：标题 14/20、副标「密码、安全、个人详情」12/16，左侧 addon-start 占位 36（avatar）。② 区块「使用情况」：卡 346×197，`免费版` 14/20、`周限额重置时间：{日期}` 12/16 次灰、右侧 `已使用 {百分比}` 14/20 次灰；`额外的使用额度` 14/20 + `从不过期` 12/16 + 右侧 `已使用 {百分比}（剩余 {额度}）` 14/20 次灰；底部 CTA「升级」346×44、radius 12、文字 14/20、`#0064d4`（深色 `#1793ff`）。③ `兑现邀请码`、`语言` 各 346×44。④ 区块「外观」：卡 346×104 分两行 52×2（中隔 1px `mx-3`）：`模式` 右侧 3 个 28×28、radius 16 圆钮 x266/295/324（aria 浅色/深色/系统）；`主题颜色` 右侧 6 个配色单选（快照里为 1×1 隐藏 radio，色块未单独量到尺寸）。 |
| 浏览器 | 390×717.4、y126.6 | 分组标题 14/20、600、次灰；权限行主文案 14/20、副标 12/16、x34，右侧值是 72×32、radius 16 的 `sheet-trigger` 文本钮（x284、pad 0 8 0 16，14/20）。分组：`其他设备上的浏览器`（自定义/允许）、`读取权限`（访问网站、填写预存凭证）、`写入和删除权限`（下载文件/请求、上传文件/请求）、`后台操作`（后台同步/允许）。底部「重置为默认」98×36 胶囊钮 x276、14/20 500、危险色 `#c01f37`；「清除云浏览器 Cookie」行 346×44、危险色 `#c01f37`，附说明 13/18 次灰。 |
| 连接器 | 390×717.4、y126.6 | 搜索框 `input[aria-label=搜索连接器]` 358×36、radius full、底 `rgba(0,0,0,.05)`（深色 `rgba(255,255,255,.12)`）、14px；分段 tab 两个各 174.5×28（x20、x195.5、y258.6，滑块 radius 16），文案「可用」「已连接」，14/20 500。区块 `精选`：3 列卡片 111.3×168、radius 16、底 `rgba(0,0,0,.05)`、gap 12（x16/139.3/262.7）；卡内标题 14/20 600、描述 12/16 次灰（Instagram/Grab/Google 日历）。其下功能分组 `效率提升` 等标题 14/20 600 次灰 + 右侧 `查看全部` 14/20 400（78×20）；行 `list-cell` 346×48：左图标 + 名称 14/20 400（x70），右侧动作 `连接`/`查看` 14/20 500（x324）。 |
| 钱包 | 390×433、y411 | 顶部说明 14/20；区块「支付方式」卡：`Link`、`Shop Pay` 两行各 346×48、radius 12，名称 14/20 400、x78，右侧 `添加` 14/20 400、x328；区块「购买记录」：一行 346×48 `预先批准的购买` 14/20 400、x78。 |
| 安全凭证存储库 | 390×347、y497 | 标题「安全凭证存储空间」；说明 14/20；右侧「添加」52×32、radius full、蓝底 `#0064d4`、白字 14/20（x322、y577）。区块「密码管理」：list-cell 346×54 两行，主名 `{服务域名}`（如 `example.com`）14/20 400、x62，账号掩码 12/16 次灰、x34 区域（形如 `a***@e***.com`，文档不记录真实账号）。 |
| 权限 | 390×717.4、y126.6 | 区块「连接器默认设置」「网页访问默认设置」：卡内选项行主文案 14/20、`执行某些操作前询问`/`始终询问`，副标 12/16；`管理权限` 列表 346×44、label 14/20、x34，右侧计数 14/20、x323：连接器 0、网站 2、空间 5、定时任务 9、直接网络协议 8；底部「将批准授权重置为默认设置」346×44、14/20 400、危险色 `#c01f37`。 |
| 消息渠道 | 390×274、y570 | 说明 14/20；区块「可用」14/20 600 次灰；`WhatsApp` 行 346×44、radius 12、文字 14/20 400、x72（左图标盒）。 |
| 设备 | 390×234、y610 | 区块「手机和电脑」14/20 600 次灰；单行 346×52：左侧设备图标，名称 14/20 400（x82，示例：{设备名}），副标 `在线 · Android` 12/16 次灰（x94）。 |
| 数据控制 | 390×623、y221 | 顶部隐私卡：标题 `我们重视你的隐私` 14/20 400、x72，说明 12/16 次灰、x72，`详细了解` 12/16 400、`#0064d4`、x72；开关行：`帮助改进我们的 AI 模型` 14/20 400、x32，说明 13/18 次灰、x28，开关 `role=switch` 36×22、radius full、底 `rgba(0,0,0,.1)`、pad 2.5、x322 y444；列表 346×44：`导入记忆`、`导出你的信息`（14/20 400、x34）、`重置{助手名}`（危险色 `#c01f37`），附说明 13/18 次灰。 |
| 帮助与支持 | 390×361、y483 | 三行均 346×56、radius 12、文字 14/20 400、x32：`Muse 帮助中心`（外链 `a`，aria「Muse帮助中心，在新标签页中打开」）、`提交反馈`、`报告问题`。 |
| 法律信息 | 390×420、y424 | 顶部提示行：说明 13/18 次灰（「回复由 AI 生成，部分内容可能不准确或不恰当。」）+ 右侧 `详细了解` 13/18 600、`#0064d4`（x294、w52）；列表 346×44、label 14/20 400、x34：Muse 隐私政策、Muse 补充条款、Meta 服务条款、Meta 隐私政策、Meta AI 服务条款。 |
| 退出 | 根页行 358×44、16/22 500 | 与普通行同规格、主字色、不标红。**本轮未点击**——会退出当前登录态，确认弹层未抓取；复刻时按普通底部确认弹层处理，不要据此判定其文案。 |

## 11. 文件库子视图、空间菜单与空间详情（390×844）

### 11.1 页头随视图切换

- 标题本身是视图下拉触发器 `button[data-slot=dropdown-menu-trigger]`：x16、y42、h40，文字 34/40、600、主字，chevron 盒 24×24（svg 18×18、次灰）。宽度随标题：`空间/文档/图片/视频/播客` 均 96×40，`系统文件` 164×40。
- 右侧按钮组 y44、gap 8：空间/文档视图为「空间选项」36×36 圆底 `rgba(0,0,0,.05)` + 创建钮 36×36 蓝底 `#0064d4`、白图标；图片/视频/播客只显示创建钮（x338）；系统文件视图无右侧按钮。
- 创建钮 aria 分别为「创建空间」「创建文档」「创建图片」「创建视频」「创建播客」。
- 视图列表下拉菜单（实测 `dropdown-menu-content`）：x16、y88、224×309、radius 16、底 `rgba(255,255,255,.76)`、`backdrop-filter: blur(60px)`、padding 6、动画 `enter 150ms cubic-bezier(.175,.885,.32,1.275)`（同 §6.5）。分组头「文件」「影音内容」12/18、600、次灰、x22、w212、h28；菜单项 212×36、radius 12、x22、文字 14/20、pad 6/8：空间、文档、图片、视频、播客、系统文件；当前项文字 `#0064d4`（深色 `#1793ff`），其余 `#111112`。
- 「空间选项」菜单（`dropdown-menu-content`）：x102、y86、224×289、同样式；项 212×36、radius 12、14/20：选择、上次打开、上次修改、创建时间、标题、网格视图、以列表形式查看。

### 11.2 各视图

| 视图 | 实测规格 |
| --- | --- |
| 空间 `/library/artifacts?view=web` | 同 §5：分组「最近」h3 18/26 600、x16 y103；卡片 358×289.5、x16 y148，下一张 y457.5（gap 20.5），radius 19.9 squircle-16；右下「更多选项」28×28（x338、y391）；信息条标题 13/18 600、副标 12/16 次灰。 |
| 文档 `/library/documents` | 页头同上，标题「文档」，右侧「空间选项」+「创建文档」。内容 `px-4 pt-2` → 分组「最近」h3 18/26 600；网格同资源库（`minmax(min(100%,240px),1fr)`、gap20），单卡 358×289.5、radius 19.9；卡内是整页文档缩略预览（白底内嵌长文，h1 30/34 600、h2 24/31.2 600、p 16/26 400、链接 16/26 `#0064d4`，均被缩放装在预览框）；底部信息条高 65：文件图标 + 文件名 `{示例文档}.md` 13/18 600、副标 `文本 · 20h 前` 12/16 次灰。 |
| 图片 `/library/images` | 页头「图片」+「创建图片」。内容 `px-4 pt-4 pb-16`，内层 `-mx-1 grid` 网格：CSS 变量 `--hatch-media-grid-gap: 4px`（移动）/`8px`（md 起 8px），`grid-template-columns: repeat(auto-fill, minmax(max(min(200px, (100%-2gap)/3), (100%-7gap)/8), 1fr))`。390 下实测 3 列、gap 4，首个 tile 119.3×119.3、x12、y108、radius 19.9（squircle-16）、1px `fill-divider` 描边、底 `fill-secondary`（`#f3f4f5`），`img` 绝对铺满 `object-cover`；tile 本体是 `button[data-slot=context-menu-trigger]`，无标题文字；悬停遮罩 `squircle-16 bg-fill-secondary-elevated-hover`（组件类）。 |
| 视频 `/library/video` | 页头「视频」+「创建视频」；空态 `h2`「暂无视频」15/20 500、主字，水平居中（x165、y474），无插图。 |
| 播客 `/library/podcasts` | 页头「播客」+「创建播客」；空态 `h2`「还没有播客」15/20 500，x158、y474。 |
| 系统文件 `/library/files` | 页头标题触发 164×40，无右侧按钮。表头：`名称` 13/18 600、x26 y128；`上次修改` 13/18 600、x312 y128。行 `div[role=button]`：x14、w362、h50、步长 51（无可见横线）；行内 x66 起：主名 13/18 400、副标 12/16 次灰（`文件夹` / `Text · 886 B`）；右侧修改时间 12/16 次灰（x344、y732 示例「周一」）。内容：agents/assets/config/data/docs/dreams/hooks/memory/subscriptions/user/workspace 共 12 个文件夹 + `AGENTS.md`（Text · 886 B）。 |
| 空间详情 `/library/artifacts/<slug>` | 全屏内嵌页面（html 306KB，含 iframe），没有常规 Muse 页头；顶部浮层：标题 16/22 600、x20 y19（如「示例空间」），右侧圆钮 36×36、y11.5、图标次灰：`更多选项` sheet-trigger 在 x298、`关闭` 在 x342。底部主导航仍在 y792、h52。顶部「更多选项」打开底部弹层 `sheet-content` 390×98、y746、radius top24、底 `#fcfcfc`、开 500ms `(.4,0,.2,1)`；唯一行 `sheet-close`「移到资源库」358×46、x16 y782、radius 12、文字 16/22 400、pad 12/16。页面主体内容（iframe 内）属于空间自身页面，不套 Muse 设计系统。 |

- 创建行为：点击「创建空间」不弹表单，而是跳到 `/` 主聊天并把输入框 `textarea` 预填为 `"I want to create "`（textarea 实测 x65 y737、220×24、15/24、400、主字）。其余创建钮为同组按钮，本轮只实测了创建空间这一条路径。
- 图片 tile 的 `context-menu-trigger` 打开后的菜单未展开抓取；`空间选项` 中「网格视图/以列表形式查看」切换后的列表布局未抓。

## 12. 目标 / 动态 / 点子二级弹层与菜单（390×844）

### 12.1 /goals 目标

| 弹层 | 源按钮 | 实测规格 |
| --- | --- | --- |
| 目标头部选项 | 页头 `button[aria-label=目标选项]`（36×36） | `sheet-content` 390×217、y627、radius top24、bg `#fcfcfc`、`max-h-[80vh]`、开 500ms `enter cubic-bezier(.4,0,.2,1)`；sr-only 标题「菜单」；三行 button x16、w358、radius 12、pad 12/16、文字 16/22 400、主字，行间夹 0.5px 分隔（`dropdown-menu-separator`，x24、w342、`mx-2 my-1.5`）和 4px 行 gap：① `显示辅助字幕` h48（y663，`role=checkbox`，左侧 24×24 槽内有 18×18 勾，文本 x64）② `自动排序` h46（y723.5，`role=checkbox`，左侧空 24×24 占位槽，文本 x64）③ `已完成的目标` h46（y782，文本 x60，普通按钮）。 |
| 目标行选项 | 目标行 `button[aria-label=目标选项]`（24×24、x350） | `sheet-content` 390×307、y537；sr-only「菜单」；五行 button x16 w358 h46、radius 12、pad 12/16、文字 16/22 400、x60：讨论、重命名、添加子目标、已完成、删除（危险色 `#c01f37`，深色 `#fa4758`）；行距按 46 步进（y573/631.5/677.5/723.5/782；前两行间隔 58.5、后为 46 因为后续行可能带分隔/不同 padding）。 |

### 12.2 /feed 动态

| 弹层 | 源按钮 | 实测规格 |
| --- | --- | --- |
| 编辑动态版块指示 | 页头 `button[aria-label=编辑动态版块指示]`（36×36、x338 y44） | 居中 `dialog-content`：外框 358×464、x16 y190、radius 39.8（`squircle-32`，32×1.24418），内层 `dialog-surface` 底 `#fcfcfc`（深色 `#181819`）、`shadow-blur-elevation-03`、无边框；padding 0。头部 x40 y206 w282：h2「动态版块说明」18/26 600，描述 16/22 400 次灰（y236、h66）；右关闭钮 28×28、x330 y206、圆底 `rgba(0,0,0,.05)`（深色 `rgba(56,56,56,.8)`）、图标白/黑。表单区 `px-6 pb-6`：textarea 310×260、x40 y318、底 `bg-bg-secondary #f3f4f5`（深色 `#181819`）、radius 16、pad 10/12、14px 正文；默认文案「为我打造一个关于我兴趣的动态版块。保持内容简洁直接。确保可快速浏览。尽量避免点击诱饵。」；底部两枚 149×36、radius full、pad 0 14、14/20 500：「取消」底 `rgba(0,0,0,.05)`（深色 `rgba(255,255,255,.12)`）、「保存」蓝底 `#0064d4`（深色 `#1793ff`）、白字，位于 y594、x40/x201、gap12。 |
| 动态单元选项 | 单元 `button[aria-label=动态单元选项]`（36×36、x346 y116） | `sheet-content` 390×183.5、y660.5、radius top24、底 `#fcfcfc`、开 500ms；把手 20；sr-only「菜单」；主体 `dropdown-menu-sheet-body` → `flex flex-col gap-1 px-4 pb-4`：时间戳 `div.text-caption-2.px-2.pt-1.5.pb-2` 358×27、11/13 400 次灰 x24 y702（如「12月16日星期三11:39」）；行 button 358×46、x16、radius 12、pad 12/16、文字 16/22 400、x60：`我为何创建此内容`（y723.5）；分隔线 `dropdown-menu-separator` 342×0.5、x24 y775.5、`rgba(0,0,0,.1)`（深色 `rgba(255,255,255,.12)`）；`删除`（y782）危险色 `#c01f37`（深色 `#fa4758`）。 |

### 12.3 /ideas 点子

| 弹层 | 源按钮 | 实测规格 |
| --- | --- | --- |
| 点子行更多菜单 | 行尾 `button[data-slot=dropdown-menu-trigger][aria-label*="更多选项"]`（24×24，透明底） | `dropdown-menu-content role=menu`：实测 x150、y192、224×132.5、radius 16、底 `rgba(255,255,255,.76)` + `blur(60px)`、padding 6、`enter 150ms cubic-bezier(.175,.885,.32,1.275)`；3 个 `dropdown-menu-item` 212×36、x156、radius 12、pad 6/8：文字 14/20 400、x194：`立即开始`（y198）、`更多类似内容`（y246.5）、`不感兴趣`（y282.5，危险色 `#c01f37`，深色 `#fa4758`）；无图标。 |
| 点子详情 | 点子行主按钮（x72、w266、h104 的无边框按钮） | `sheet-content` 390×604、y240、radius top24、底 `#fcfcfc`、pad 0 0 32、把手 48×4（y252）。内容滚动区 390×500（y240–740），内 `flex flex-col gap-4 px-6 py-5`（x24、w342）：h2 标题 18/26 600、主字（y261）；描述 p 16/22 400、次灰（y302）；h4「包含哪些内容」16/22 600（y432）；捆绑包列表：行 `role=checkbox` 366×64、x12、radius 24.88（`squircle-20`）、pad 10/12、gap12，行首文档图标（24）+ 标题 14/20 600 + 副标 14/20 400 次灰，右侧 checkbox 20×20（x346，选中时 `text-text-success`），行间分隔线为 `after:` 伪元素 1px、`start:68px`、`end:12px`、`bottom:0`，末行隐藏；两行实测 y460、y524。h4「如何运作」16/22 600（y604）；说明 p 16/22 400 次灰（y632）。右上关闭钮 32×32、x342、y256、圆底 `rgba(255,255,255,.76)`（深色 `rgba(56,56,56,.8)`）。底部固定操作条：`更多选项` 44×44、x24 y748、圆底 `rgba(255,255,255,.76)`（深色 `rgba(56,56,56,.8)`）、圆形按钮；主按钮「立即开始」290×44、x76 y748、radius full、蓝底 `#0064d4`（深色 `#1793ff`）、白字 14/20 600、pad 0 12 0 8（左侧图标槽）。 |

## 13. 新增二级界面的深色实测（2026-12-16，真 Chrome `.dark`）

在真 Chrome 的落地页面上给 `<html>` 加 `.dark`、去 `.light`、设 `color-scheme:dark` 后直接量测；尺寸、圆角、字级、间距与浅色完全一致，仅颜色变化：

| 界面 | 浅色实测 | 深色实测 |
| --- | --- | --- |
| 页面底 / 子页 sheet 底（设置、更多、空间详情、目标选项、动态单元、点子详情） | `#fcfcfc` | `rgb(24,24,25)` = `#181819` |
| 主文字 / 图标 | `#111112` | `#fff` |
| 次文字、分组标题、副标、时间戳、关闭与更多图标 | `rgba(0,4,9,.59)` | `rgba(242,247,255,.53)` |
| 页头/设置返回钮、行内 36px 圆钮、设置外层卡片、输入/搜索框、取消钮、邀请码条 | `rgba(0,0,0,.05)` | `rgba(255,255,255,.12)` |
| 设置卡片内分隔线、退出前分隔线 | `rgba(0,0,0,.04)` | `rgba(255,255,255,.06)` |
| 下拉菜单 / 点子更多菜单底 | `rgba(255,255,255,.76)` + blur60 | `rgba(56,56,56,.8)` + blur60 |
| 菜单当前项/链接、蓝色主操作（创建钮、升级、保存、立即开始、添加） | `#0064d4` | `#1793ff`（`rgb(23,147,255)`） |
| 危险项（删除、重置、清除 Cookie、不感兴趣） | `#c01f37` | `#fa4758`（`rgb(250,71,88)`） |
| 设置子页卡片底（`bg-fill-secondary-elevated`） | `rgba(0,0,0,.05)` | 设计令牌为 `rgba(255,255,255,.12)`（卡片外框与行内透明底一致） |
| 动态编辑弹窗 | 表面 `#fcfcfc`、textarea `#f3f4f5`、取消 `rgba(0,0,0,.05)`、保存 `#0064d4` | 表面 `#181819`、textarea `rgb(24,24,25)`（`bg-bg-secondary` 深色同值，靠内边距区分）、取消 `rgba(255,255,255,.12)`、保存 `#1793ff`；关闭钮 `rgba(56,56,56,.8)` |
| 点子详情关闭钮/更多选项钮 | `rgba(255,255,255,.76)` | `rgba(56,56,56,.8)` |
| 菜单悬停/焦点底 | `rgba(0,0,0,.05)` | `rgba(255,255,255,.12)`（`--fill-secondary-elevated`） |
| 图片 tile 描边 / 卡片 1px 描边 | `rgba(0,0,0,.1)` | 深色 `rgba(255,255,255,.06)`（按站点卡片实测规则与 `tokens.md`） |
| 视频/播客空态标题、目标选项、动态时间戳 | 主字/次灰 | 主字 `#fff` / 次灰 `rgba(242,247,255,.53)` |

未逐页复测的深色界面（连接器卡片内部图标、钱包/设备/法律等其余子页、图片 context menu）按同一套语义令牌推导；仅已知：所有底部 sheet 底 `#181819`、把手 `#525456`、主操作 `#1793ff`、危险 `#fa4758`、次灰 `rgba(242,247,255,.53)`，结构尺寸不变。

## 14. 覆盖范围与边界（更新）

- 已覆盖：移动端主聊天、旁聊抽屉、更多弹层、状态弹层；/feed、/ideas、/goals、/library 四个路由页；邀请、设置根页 + 11 个设置子页（通用、浏览器、连接器、钱包、安全凭证存储库、权限、消息渠道、设备、数据控制、帮助与支持、法律信息）；文件库 6 个视图与空间详情；空间下拉/空间选项菜单；目标头部/行选项；动态版块编辑、动态单元选项；点子更多菜单与点子详情；这些界面的浅色 + 关键代表界面深色实测（列表见 §9 与 §13）。
- 未覆盖：设置「退出」确认弹层（刻意未点，避免退出用户登录态）；设置浏览器权限项右侧各选择弹层、连接器连接流程；`创建空间` 之外的创建按钮具体预填文案与创建后流程；图片 tile 的 context menu、空间「更多选项」里「移到资源库」执行后的页面；目标类别点击后的聊天预填；动态卡片内链接/图片全屏页；hover/active/pressed 瞬时态与过渡帧；非中文界面文案差异；手机原生 App。以上只影响交互流程与个别瞬时色，不影响已给的布局/令牌/组件规格。
- 说明：文中花括号 `{...}` 的日期、百分比、设备名、助手名、服务域名等为脱敏占位，不代表站点固定文案；布局尺寸与组件类名为实测。
- 手机原生 App 不在范围，本库只覆盖 Web 界面。
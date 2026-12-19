# 落地页（营销页与登录面板）

> **证据等级**：B（muse.ai 未登录首页的 SSR 文本、类名、`landing-*` 样式与 GSAP 规则；未做逐断点渲染截图实测）。动效运行时表现与未采集断点为 D；见 [`evidence.md`](evidence.md)、[`coverage.md`](coverage.md)。

来源：muse.ai 未登录首页的 SSR 文本、类名与 `landing-*` 自定义样式。营销页与登录面板是同一页（Hero 下方直接嵌入登录表单）。

## 1. 区块顺序

1. **吸顶头部**：左侧品牌，右侧「Log in」胶囊按钮（`h-9 px-4 text-subheadline-medium rounded-full`，`bg-hatch-primary-action-background`，`hover:brightness-95 active:brightness-90`）。
2. **Hero**：大字标题（Rebus 轮播词）+ 登录面板。
   - 标题句式：`Muse, AI that {sorts your email / books reservations / shops for you / saves you money / manages calendars / builds fitness plans / gets it done for you}`，动词短语逐词进退场轮播（参数见 `motion.md` §6）。标题中嵌一个行内圆形头像槽（`1.073em`，`.5px solid rgba(0,0,0,.47)` 描边，按下有蓄力动画）。
   - 登录面板（`max-w-102`=408px，居中）：标题 `text-body text-text-secondary h-11 flex items-center justify-center`（“Log in or create an account”）→ 表单 `mt-1.5` → 字段 label `text-subheadline text-text-secondary mb-1 px-2` → 输入框 `h-[54px] w-full rounded-20 px-4 py-2.5 text-body bg-fill-secondary-elevated placeholder:text-text-secondary`（`focus-visible:outline`，`-outline-offset-1`）→ 说明 `text-caption-1 text-text-secondary mt-2 px-1.5`，链接用 `text-hatch-accent`+ 下划线 hover → 主按钮 `Continue`：`w-full h-11 rounded-full px-3.5 text-body-medium bg-hatch-accent text-text-white mt-5 hover:brightness-95 active:brightness-90 disabled:opacity-30`。
   - 下方还有一条「Learn more」文字链接（`text-hatch-accent`，hover/active 下划线）。
3. **Built around your whole life** — 导语 + 三块内容：
   - “Give Muse a goal or task and it handles the rest…”（功能总览）
   - **Muse Secure VM** — “Every user receives their own cloud computer…persistent, isolated Linux computer with a full browser…”
   - 其余小标题：*Personal, capable and effortless*（“Chat with your agent using the Muse app on mobile, desktop or directly in WhatsApp, by message or with voice mode.”）
4. **Stay in control of what your agent does** — 审批与审计（“Approve actions… See a complete audit trail…”）。
5. **An agent you can trust, with options you control** — 安全与隐私（Secure Virtual Machine、发送邮件/购买前确认），CTA 文案“See how Muse protects you”。
6. **Proactively helps with your goals and suggests ideas** — 主动性、记忆与反思。
7. **Connects to your apps and builds its own tools** — 连接邮箱/日历/Instagram；缺工具时自建。
8. **Get the most out of your Muse** — 入门导览：“A guided tour of Muse, from setting a first goal to seeing it through.” + “Learn more about Muse”。
9. **博客卡片**：“How We Designed Muse” / “How We Built Safety Into Muse” / “Muse for Business”，入口“Read more on the Muse blog”。
10. **Ready to try Muse?** — 结尾 CTA「Log in」。
11. **页脚**：`© Meta 2026` · Privacy Policy · Cookie Policy · Terms。

## 2. 排版断点

| 用途 | 手机（<48rem） | ≥48rem（768） | ≥64rem（1024） | 特殊 |
| --- | --- | --- | --- | --- |
| Hero 大标题 `text-landing-hero-display` | 47px/52，字重 500，字距 -.01em | 48px/56 | 62.445px/1.1 | 视口高 ≤699px 时降为 34px/40 |
| 区块标题 `text-landing-section-heading` | `title-2-medium` 22/28 500 | `lg-title-2-medium` 40/46 500 | 同 | |
| 区块正文 `text-landing-body` | `body` 16/22 400 | `title-3` 18/26 400 | 同 | 加粗版用 `-medium` |
| Hero 顶部留白 `.landing-hero-lockup-position` | `calc(7vh - 24px)` | `calc(12vh - 32px)` | `calc(18vh - 32px)` | 高≤699px：`calc(4vh - 24px)`；≥64rem 且高≤850px：`calc(14vh - 32px)` |
| 标题上下间距 `.landing-hero-headline-gap` | 上 24 / 下 16 | 同 | 同 | 高≤699px 时下 4px |

## 3. 落地页控件

- **文字链接**：`cursor-pointer text-hatch-accent`，hover/active 下划线（`text-decoration-color: currentColor`），行内 `whitespace-normal`。
- **输入框**：见 §1；圆角 20、高 54、字号 16/22；与应用的 32 圆角输入胶囊不同。
- **主按钮**：44 高全宽胶囊；次按钮 36 高（头部 Log in）。
- **卡片/媒体**：使用 `squircle-24/32` 连续圆角；媒体网格间距 `--hatch-media-grid-gap: 4px（手机）/ 8px（≥768）`；图片格 `112px`（手机）/`170px`（≥640）。
- **主题段落**：某些全屏视频段会让页面切深色（头部/正文颜色过渡 `.5s ease-in-out`），背景容器 `.landing-video-theme-section`、头部 `.landing-sticky-header-theme`。
- **品牌字标**：`meta-wordmark.svg` 做 `mask`（`50% / auto 300%`），颜色用 `--icon-primary`。

## 4. 与应用内的一致性 / 差异

| 项 | 落地页 | 应用内 |
| --- | --- | --- |
| 主按钮 | `h-11 px-3.5 rounded-full text-body-medium bg-hatch-accent` | 同规格（如授权/提交类按钮） |
| 头部按钮 | `h-9 px-4 text-subheadline-medium` | `h-9 px-3.5`（内边距 14 vs 16） |
| 输入框 | `h-[54px] rounded-20 bg-fill-secondary-elevated` | 浮动胶囊 `rounded-32 bg-fill-blur-thick + blur 36` |
| 正文 | 16/22 → 18/26 | 16/22（回复 16/26） |
| 强调色 | 同 `#0064d4` / 深色 `#4b93ff` | 同 |
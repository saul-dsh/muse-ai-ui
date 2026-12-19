# 移动端真机验证清单（待测）

> **证据等级**：D（当前只有 Chromium 390×844 设备模拟与 `env()` 换算；iOS Safari / Android Chrome 真机结果尚未采集，下表对应栏保持“待测”）。在补齐真机记录前，不得把安全区、软键盘、滚动锁定或手势关闭写成真机实测；回填后同步更新 [`coverage.md`](coverage.md) 与 [`evidence.md`](evidence.md) 的日期与等级。见 [`mobile.md`](mobile.md) §9。

## 1. 状态与分栏结论

截至 2026-12-19：**iOS Safari 真机：未测；Android Chrome 真机：未测**。现有 Chromium 模拟结论只覆盖 390×844、DPR 2、触屏、无刘海/无安全区（`env(safe-area-inset-*)` 返回 0）的渲染，不等于真机行为。

| 检查项 | Chromium 390×844 模拟 / 源码结论（现有） | iOS Safari 真机（待填） | Android Chrome 真机（待填） |
| --- | --- | --- | --- |
| 底部安全区 | 底栏 `52px + env(safe-area-inset-bottom)`；输入层底边 `66px + env(safe-area-inset-bottom)`；弹层额外加安全区（`mobile.md` §6–§8） | 待测：有 Home Indicator 机型底栏应为 86px、输入层底边 100px | 待测：手势导航条下底栏/输入层不被遮挡 |
| 横屏左右安全区 | 壳层/输入层/抽屉/弹层已写 `env(safe-area-inset-left/right)`（源码规则）；模拟安全区为 0 | 待测：横屏刘海/灵动岛侧不压内容 | 待测：横屏挖孔侧不压内容 |
| 软键盘可视高度 | Android `interactive-widget=resizes-content` 支持；iOS 用 `env(keyboard-inset-height, 0px)` 兜底但支持度有限（`mobile.md` §1/§9） | 待测：记录 `window.innerHeight` 与 `window.visualViewport.height` 差 | 待测：键盘弹出后内容区/底栏是否让位 |
| 输入框不被遮挡 | 输入胶囊 `fixed` 在底栏上方 66px；聊天区底部预留输入区高度（`mobile.md` §4–§5） | 待测：聚焦输入后输入胶囊与最后一条消息仍在可视区 | 待测：聚焦输入后输入胶囊与最后一条消息仍在可视区 |
| iOS 输入框字号 | 应用内输入规格 `15px/24px`（桌面/原站）；真机防聚焦缩放尚未在 CSS 中强制 | 待测：可聚焦输入需≥16px（P 级兼容约束），确认不会自动放大页面 | N/A（Android Chrome 一般无自动缩放） |
| 弹层/抽屉滚动锁定 | 弹层内部 `overflow-y:auto; overscroll-behavior:contain`；背景锁定尚未在样板中逐项验证 | 待测：弹层打开时背景页面不滚动，弹层滚动到底不穿透 | 待测：同上，含下拉刷新/overscroll 行为 |
| 手势关闭与返回 | Radix Sheet 拖拽关闭规则来自组件用法（B/P）；模拟未做手势测试 | 待测：下拉关闭/点遮罩关闭/Esc（外接键盘）一致；关闭后焦点归还 | 待测：系统返回键/手势返回与页面弹层关闭行为一致 |
| 滚动与拖拽冲突 | 弹层内容 `overscroll-contain`；拖拽把手 48×4（`mobile.md` §7） | 待测：内容长列表滚动时不误触下拉关闭 | 待测：同上 |
| 触摸目标 | `.muse-hit-44` 在 `pointer: coarse` 下扩到 44×44px（`muse-kit.css`） | 待测：底栏、行尾按钮、关闭钮点击不误触 | 待测：同上 |
| 主题与系统栏 | `theme-color` 浅色 `#fcfcfc`、深色 `#17171a`；主题切换监听 `prefers-color-scheme`（源码规则） | 待测：系统浅/深色切换后刷新/首帧与安全区背景一致 | 待测：同上 |
| 减弱动效 | `prefers-reduced-motion: reduce` 关闭抽屉/弹层/路由动画（`motion.md` §7） | 待测：开启“减弱动态效果”后无位移动画 | 待测：开启“移除动画”后无位移动画 |

## 2. 真机记录模板

| 字段 | iOS Safari | Android Chrome |
| --- | --- | --- |
| 设备型号 | 待填 | 待填 |
| 系统版本 | 待填（iOS __） | 待填（Android __） |
| 浏览器版本 | 待填（Safari __） | 待填（Chrome __） |
| 视口 / DPR / 方向 | 待填 | 待填 |
| 测试日期 | 待填 | 待填 |
| 测试构建（commit） | 待填 | 待填 |
| 结果汇总（通过 / 失败项） | 待填 | 待填 |
| 失败项截图/录屏链接 | 待填 | 待填 |

## 3. 执行步骤

1. 在仓库根目录启动静态服务：`python -m http.server 8000`，真机与电脑同一局域网，打开 `http://<电脑局域网IP>:8000/assets/demo-mobile.html` 与 `assets/demo-mobile-routes.html`（若后续部署 GitHub Pages，直接用 Pages 地址）。
2. 分别打开浅色/深色（系统主题切换或 `.dark`）并把下面 5 组操作各做一遍：聊天输入聚焦、打开左抽屉、打开底部弹层、滚动弹层内长列表、系统返回/手势返回。
3. 在 Safari Web Inspector（iOS）或 Chrome `chrome://inspect`（Android）控制台记录：
   - `window.innerHeight`、`window.visualViewport.height`、`window.visualViewport.offsetTop`；
   - 输入胶囊 `getBoundingClientRect().bottom` 与视口高度差；最底部消息是否可见；
   - `getComputedStyle(document.documentElement).getPropertyValue('--safe-test')` 通过临时元素测量 `env(safe-area-inset-bottom)` 的实际值；
   - 输入框计算字号（确认 iOS 是否≥16px，记录是否触发页面放大）。
4. 将实际值填入上表，替换“待测”；失败项写成“现象 + 复现步骤 + 期望 + 实际”。
5. 回填后把 `coverage.md` 移动端各行的“平台/说明”补上真机版本与日期；只有真机通过的项才允许标 `✅`，未测项仍保持 `◐`/`—`，并同步 `evidence.md` 版本矩阵。

## 4. iOS 输入框防缩放处理（P 级兼容约束）

原站应用内输入为 `15px/24px`，桌面与 Chromium 模拟正常；iOS Safari 对可聚焦输入字号 `<16px` 会在聚焦时自动放大页面。生成移动端界面时二选一并在 PR 记录：

- 方案 A（推荐）：只在 iOS 触屏环境覆盖输入字号到 16px，保持视觉上仅 1px 差异：

```css
@supports (-webkit-touch-callout: none) {
  .muse-composer textarea,
  .muse-composer input,
  .muse-input,
  .muse-search input {
    font-size: 16px;
  }
}
```

- 方案 B：保留 15px 原样，接受聚焦缩放，并在页面禁用用户缩放（不推荐，会伤害低视力用户）。

上述样式尚未写入仓库 CSS；真机验证前按项目需要决定是否加入 `muse-kit.css` 或应用层样式，并把结果回填到本文件与 `coverage.md`。
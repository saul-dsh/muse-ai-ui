# 覆盖率矩阵与未覆盖清单

> **证据等级**：A+B/C/D（原站渲染、源码、安装包静态分析与推导的项目结论）与 P（项目自定规范）混合；本表只汇总逐项覆盖与缺口，每行具体等级见“等级”列，分级定义与版本矩阵见 [`evidence.md`](evidence.md)。

图例：**✅** 已逐项采集；**◐** 关键代表/部分实测；**○** 仅原站源码、类名或静态规则可见；**—** 未测 / 未覆盖；**N/A** 不适用。证据等级 A/B/C/D/P 的含义与采集环境见 [`evidence.md`](evidence.md)。

所有 Web 数值来自 Windows 本机 Chrome 登录态；移动端为 Chrome DevTools 390×844 设备模拟 + 无头 Chrome 量测，**不是 iOS / Android 真机**。深色数据是在真实页面强制加 `<html>.dark` 后量测，不等于设置菜单切换路径；“键盘焦点”“减弱动效”列的 `○` 只表示源码里读到对应规则，未做逐页交互验证。各组件的状态补齐与可访问性要求（含焦点管理、live region、对比度）见 [`states.md`](states.md)、[`accessibility.md`](accessibility.md)；移动端真机验证分栏与待填记录见 [`mobile-device-checklist.md`](mobile-device-checklist.md)，当前为未测。

## 1. 覆盖率矩阵

| 界面 / 弹层组 | 平台 | 默认（浅色） | 深色 | 展开 / 弹层 | 键盘焦点 | 减弱动效 | 采集 / 复核 | 证据链接与说明 | 等级 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 桌面外壳：Dock 72 + 会话侧栏 280 + 聊天列 768 + 右面板 ≥312 | Web桌面 | ✅ | ◐ 2026-12-16 关键值 | ○ 折叠/类名规则 | ○ `focus-visible` 类名 | ○ 过渡/`motion-reduce` 类名 | 2026-12-15/16 | [`app-layout.md`](app-layout.md) §1–§8 | A+B |
| 聊天流 + 输入区 + 消息操作栏 | Web桌面 | ✅ | ◐ 关键值 | ○ hover/focus 显现规则 | ○ | ○ | 2026-12-15/16 | [`app-layout.md`](app-layout.md) §3–§4；[`components.md`](components.md) §2–§3 | A+B |
| 组件：按钮 / 输入 / 气泡 / 分段 / 列表行 / 滚动条 / 浮层细节 | Web桌面（主） | ✅ | ◐ 深色关键值 | ○ 类名规则 | ○ `focus-visible`/disabled 类名 | ○ 过渡/减弱动效类名 | 2026-12-15/16 | [`components.md`](components.md) §1–§9 | A+B |
| 桌面弹层：邀请 / 旁聊选项 / 对话操作 / 消息菜单 / 设置 | Web桌面 | ◐ 跨端复用的结构与令牌 | ◐ 令牌复用 | ◐ 移动端同组件实测 | — | ○ | 2026-12-15/16 | [`app-layout.md`](app-layout.md) §5；[`components.md`](components.md) §6；[`mobile-routes.md`](mobile-routes.md) §6 为移动端实测 | A+B+D |
| 落地页与登录面板（未登录） | Web桌面 | ○ SSR/样式 | ○ 令牌（未逐屏测） | ○ 轮播/滚动规则 | ○ `focus-visible` 类名 | ○ GSAP/减弱动效规则 | 2026-12-15 | [`landing.md`](landing.md)；[`motion.md`](motion.md) §6 | B |
| 移动主聊天：顶栏 + 聊天流 + 输入胶囊 + 底栏 | 移动 390×844 模拟 | ✅ | ◐ 真 Chrome `.dark` 关键值 | ○ 弹层入口类名 | ○ | ○ | 2026-12-16 | [`mobile.md`](mobile.md) §1–§10；[`mobile-routes.md`](mobile-routes.md) §9 | A+B |
| 旁聊左抽屉 + 旁聊选项短弹层 | 移动 390×844 模拟 | ✅ | ◐ 关键值 | ✅ | — | ○ | 2026-12-16 | [`mobile.md`](mobile.md) §7；[`mobile-routes.md`](mobile-routes.md) §6.4 | A+B |
| 更多底部弹层 + 状态底部弹层 | 移动 390×844 模拟 | ✅ | ◐ 关键值 | ✅ | — | ○ | 2026-12-16 | [`mobile.md`](mobile.md) §7；[`mobile-routes.md`](mobile-routes.md) §6.1 | A+B |
| `/feed` 动态（含版块编辑、动态单元选项） | 移动 390×844 模拟 | ✅ | ◐ 动态编辑弹窗已复测 | ✅ | — | ○ | 2026-12-15/16 | [`mobile-routes.md`](mobile-routes.md) §2、§12.2、§13 | A+B |
| `/ideas` 点子（含更多菜单、点子详情） | 移动 390×844 模拟 | ✅ | ◐ 关键代表 | ✅ | — | ○ | 2026-12-15/16 | [`mobile-routes.md`](mobile-routes.md) §3、§12.3、§13 | A+B |
| `/goals` 目标（含头部、行选项） | 移动 390×844 模拟 | ✅ | ◐ 关键代表 | ✅ | — | ○ | 2026-12-15/16 | [`mobile-routes.md`](mobile-routes.md) §4、§12.1、§13 | A+B |
| `/library/artifacts` 文件库（6 视图、空间详情、空间菜单） | 移动 390×844 模拟 | ✅ | ◐ 关键代表 | ✅ | — | ○ | 2026-12-15/16 | [`mobile-routes.md`](mobile-routes.md) §5、§11、§13；图片 context menu 未覆盖 | A+B |
| 设置根页 + 11 个子页 | 移动 390×844 模拟 | ✅ | ◐ 根页/通用/浏览器/连接器复测，其余按令牌推导 | ✅ | — | ○ | 2026-12-16 | [`mobile-routes.md`](mobile-routes.md) §6.3、§10、§13 | A+B+D |
| 邀请好友弹层 | 移动 390×844 模拟 | ✅ | ◐ 关键代表 | ✅ | — | ○ | 2026-12-15/16 | [`mobile-routes.md`](mobile-routes.md) §6.2、§13 | A+B |
| 对话操作下拉菜单（DropdownMenu） | 移动 390×844 模拟 | ✅ | ◐ 关键代表 | ✅ | — | ○ | 2026-12-15/16 | [`mobile-routes.md`](mobile-routes.md) §6.5、§13 | A+B |
| 消息菜单（底部弹层） | 移动 390×844 模拟 | ✅ | ◐ 关键代表 | ✅ | — | ○ | 2026-12-15/16 | [`mobile-routes.md`](mobile-routes.md) §6.6、§9、§13 | A+B |
| 窗口壳 / 标题栏 / 主题三态 / 原生桥接 | Windows 6.22 基线 + 6.33 关键差异复核（静态） | ○ 包内源码 | ○ 源码/桥接规则 | — | — | ○ scrim 150ms 源码 | 2026-12-16 / 2026-12-19 | [`windows-app.md`](windows-app.md) §1、§4、§6、§8–§9、§13 | C |
| Dock 78 / 锁定桌面布局 / 字体回退 | Windows 6.22 基线 + 6.33 关键差异复核（静态） | ○ 包内源码 | ○ 令牌/主题跟随 | — | — | ○ 入场/Lottie 源码 | 2026-12-16 / 2026-12-19 | [`app-layout.md`](app-layout.md) §1；[`windows-app.md`](windows-app.md) §3、§5、§13；[`motion.md`](motion.md) §4 | C+B |
| Windows 设置项差异（文案与布局） | Windows 6.22 基线 + 6.33 关键差异复核（静态） | ○ 包内源码 | ○ 源码规则 | — | — | — | 2026-12-16 / 2026-12-19 | [`windows-app.md`](windows-app.md) §7 | C |
| 原生 WinUI 登录 / 首次引导 / 错误恢复页 | Windows | — | — | — | — | — | 未采集 | [`windows-app.md`](windows-app.md) §12：不在 Hatch 令牌体系内 | 未覆盖 |

> “50+ 份”口径：采集日志里的 50+ 是 DOM/样式快照份数（含同一界面的不同弹层、状态与轮次），不是 50+ 个独立页面；上表按界面/弹层组归类，可直接核对覆盖与缺口。原始快照含账号内容，未入库，详见 [`evidence.md`](evidence.md) §3。

## 2. 未覆盖与已知缺口

- **交互深水区**：设置「退出」确认弹层（刻意未点，避免退出登录态）；设置浏览器权限项右侧各选择弹层；连接器连接/授权流程；`创建空间`之外的创建按钮预填与创建后流程；图片 tile 的 context menu；空间「更多选项 → 移到资源库」执行后的页面；目标类别点击后的聊天预填；动态卡片内链接/图片全屏页。
- **状态**：hover / active / pressed 过渡帧与瞬时色未逐帧采集；键盘焦点管理（焦点陷阱、关闭后归还、Esc、`aria-expanded`/`aria-modal`/`aria-live`、焦点顺序）、减弱动效运行时行为未逐页验证，均需要后续浏览器自动化补测。要求与逐组件补齐规则已写在 [`accessibility.md`](accessibility.md) 与 [`states.md`](states.md)（B 级已确认 + P 级补齐），不是运行时通过。
- **移动真机**：iOS Safari / Android Chrome 真机未测；安全区 `env(safe-area-inset-*)`、软键盘弹出时的可视高度与输入框避让、iOS 输入框字号、滚动锁定与手势关闭目前只有类名/模拟/推导依据，按 [`mobile-device-checklist.md`](mobile-device-checklist.md) 执行并回填后再升级覆盖率。
- **可访问性对比度**：按 sRGB 相对亮度手算，浅色三级/四级文字、深色三级文字与深色主按钮白字不达 WCAG 2.2 AA 普通文字4.5:1；处理边界见 [`accessibility.md`](accessibility.md) §6。
- **Windows**：仅有 MSIX 静态分析，没有登录态逐屏截图；6.33 只做关键差异复核，不是全量重测；UIA 可访问名称、高对比度模式（`forced-colors`）、多显示器 DPI 缩放、触摸板手势、托盘菜单、原生 Toast 样式、不同 Windows 版本标题栏按钮像素差异未测。
- **主题**：未逐页复测的深色界面为 D 级令牌推导；账号通过 `<html>` 内联 `--chat-*` 自定义聊天配色时，内联优先级高于 `.dark`，见 [`tokens.md`](tokens.md) §3。
- **国际化**：非中文界面文案、RTL 布局、超长翻译未采集。
- **原生 App**：手机原生 App 不在范围，本库只覆盖 Web 界面；Windows 原生壳内登录/引导页不在 Hatch 令牌体系内。
- **自动化**：多宽度浏览器渲染检查、视觉回归与交互测试尚未接入（`tests/` 当前覆盖内容文案规则、令牌生成与文档链接一致性）。

## 3. 维护方式

- 新增页面或弹层：在矩阵加一行或更新对应组，标明平台、浅/深色、展开态、焦点/减弱动效是否真的测过、采集日期、证据文档与等级；不要把 `○` 或 `◐` 改成 `✅` 除非留下了可复核的采集记录。
- 新增文档：按 [`evidence.md`](evidence.md) §4 在开头加证据等级说明，并链接本文件。
- 复测旧页面：更新“采集/复核”日期与版本说明；未复测部分保持原状态，不要整表顺延日期。
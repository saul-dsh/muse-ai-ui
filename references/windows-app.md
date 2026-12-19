# Windows 桌面版（Muse for Windows）UI 与壳层规范

> **证据等级**：C（安装包静态分析）。6.22.0.0 为2026-12-16首次解析基线；6.33.100.0 为2026-12-19关键差异复核，不是登录态逐屏截图，也不是全量重测。复核项与未覆盖范围见 §12、§13；分级说明见 [`evidence.md`](evidence.md)，界面覆盖见 [`coverage.md`](coverage.md)。

来源：2026-12-16 静态解析本机 `WindowsApps` 下安装的 MSIX 包 `Facebook.Muse_6.22.0.0_x64__8xx8rvfyw5nnt`（版本6.22.0.0，x64，发布者Meta）。数据来自包内 `Embed\hatch\index.html`、`Embed\hatch\metaconfig.json`、`Embed\hatch\i18n\`、`Assets\Fonts\`、`AppxManifest.xml` 以及 `Muse.Root.dll`、`Muse.Core.dll`、`Muse.Auth.dll` 的可读字符串，不是网页渲染截图。

> 2026-12-19 复核：本机已更新为 `Facebook.Muse_6.33.100.0_x64__8xx8rvfyw5nnt`，重读 `Embed\hatch\index.html` 与字体目录；窗口壳、字体、锁定桌面布局、Dock 78px、标题栏主题同步等结论与下表一致。6.33 新增的 Dock 语义线性 Lottie、滚动条、分段滑块、搜索胶囊与路由页 60px 吸顶页头细节见 §13，并已并入 `motion.md`、`components.md`、`app-layout.md`、`mobile-routes.md`；本文件路径中的 6.22 为首次解析时的包版本存档。主页面仍由 WebView2 承载同一套 Hatch 前端与设计令牌，Windows 版差异集中在窗口壳、字体、响应式锁定、Dock 尺寸和原生能力桥接。

## 1. 安装包与运行架构

| 项 | 规格 |
| --- | --- |
| 包名（基线） | `Facebook.Muse_6.22.0.0_x64__8xx8rvfyw5nnt` |
| 包名（关键差异复核） | `Facebook.Muse_6.33.100.0_x64__8xx8rvfyw5nnt`（2026-12-19，复核范围见 §13） |
| 安装形态 | 带签名的MSIX/Store包，x64，默认安装到 `C:\Program Files\WindowsApps\` 下 |
| 原生壳 | WinUI 3 + Windows App SDK，`.NET 10`（工程目标 `net10.0-windows10.0.19041.0`）；主进程 `Muse.Root.exe`，另带 `Muse.ChromeHost.exe`、`Muse.FileWorker.exe` |
| Web 视图 | WebView2；包内 `Embed\hatch\index.html` 约45.96MB，是自包含HTML，CSS/JS chunks/i18n全部内嵌，没有独立 `.css`/`.js` 文件 |
| 依赖 | `Microsoft.WindowsAppRuntime.2`（≥2.5.1.0），可选依赖 `Microsoft.WebView2` |
| 页面origin | 页面脚本按 `location.origin === 'https://muse.ai'` 放行桌面注入；字体请求走 `https://muse.ai/_windows/fonts/*` |
| 原生资源 | `Assets\Fonts` 内含 `OptimisticAIVF.ttf`（231268B）、`OptimisticMonoVF.ttf`（129536B）与 `Web\` 下3个woff2字体；`Assets\Sounds` 内含 `HatchMicOn.m4a`、`HatchMicOff.m4a` |
| 系统集成 | 托盘图标 `H.NotifyIcon`；Toast通知COM激活器；`hatch://`协议用于连接器/OAuth回调；启动任务 `MuseStartupTask` 默认关闭（用户在设置中开启“开机运行”） |
| 权限声明 | `internetClient`、`runFullTrust`、`unvirtualizedResources`、约会/联系人、麦克风、摄像头、位置 |

## 2. 桌面标识：两个HTML属性

原生壳在页面加载前注入两个全局标记，页面尾部的内联脚本抢在React模块读取前把它们写到 `<html>`：

```js
if (window.__hatchWindowsApp === true) {
  document.documentElement.setAttribute("data-hatch-windows-app", "");
}
if (window.__hatchWindowsHost === true) {
  document.documentElement.setAttribute("data-hatch-windows-host", "");
}
```

| 属性 | 作用 |
| --- | --- |
| `data-hatch-windows-app` | 桌面应用布局模式：强制所有 `md:` 桌面工具类生效、禁用移动端断点、把全屏遮罩从 `duration-1000` 覆盖为 `duration-150`、把设置主面板 `min-w-[500px]` 改为 `min-w-0` |
| `data-hatch-windows-host` | Windows宿主字体模式：声明 `--font-optimistic: "Optimistic AI VF", system-ui, sans-serif` 与 `--font-optimistic-mono: "Optimistic Mono VF", ui-monospace, monospace`，并启用通过 `document.fonts.add` 注册的3个本地字体面 |

复刻时必须在首帧渲染前打标；等React挂载后再加属性会先闪一下Web/移动布局或系统字体。

## 3. 字体：Windows宿主专属 Optimistic

Web端 `--font-optimistic` 是系统字体栈 `-apple-system, BlinkMacSystemFont, system-ui, sans-serif`，站点不加载自有字体；Windows桌面版由原生壳注入本地woff2：

| 字体族 | 文件（`/_windows/fonts/`） | weight | style | display |
| --- | --- | --- | --- | --- |
| `Optimistic AI VF` | `OptimisticAI_VF_Optimized.woff2` | `400 600` | normal | `block` |
| `Optimistic AI VF` | `OptimisticAI_W_TextRegularIt.woff2` | `400` | italic | `block` |
| `Optimistic Mono VF` | `OptimisticMonoVF_W_DrkmWghtOpsz.woff2` | `300 800` | normal | `swap` |

- 原生注入脚本只在顶层窗口且origin为 `https://muse.ai` 时执行 `document.fonts.add(new FontFace(...))`。
- CSS覆盖：`:root[data-hatch-windows-host]{--font-optimistic:"Optimistic AI VF",system-ui,sans-serif;--font-optimistic-mono:"Optimistic Mono VF",ui-monospace,monospace}`。
- `body` 使用 `var(--font-optimistic),"Optimistic",system-ui,sans-serif`；`prose code` 与编辑器使用 `var(--font-optimistic-mono)`。
- 字重、字级、行高仍沿用 `tokens.md` 的400/500/600与 `text-*` 矩阵，桌面版不改字号令牌。仓库不包含字体文件；没有字体文件时用相同CSS变量回退到 `system-ui`。

## 4. 窗口壳与原生标题栏

- 原生壳使用WinUI 3 `AppWindowTitleBar`，开启 `ExtendsContentIntoTitleBar` 自绘标题栏；左侧为蓝色应用图标 + `Muse` 文本，右侧保留系统最小化/最大化/关闭按钮（Win11悬停最大化显示分屏布局）。
- 标题栏颜色随主题更新（`ConfigureTitleBarColors`、`TitleBarTheme`），壳层支持Mica/纯色背景（`MicaBackdrop`、`MicaController`、`LightBackdrop`、`DarkBackdrop`），Web内容铺满标题栏以下区域。
- 页面不写死标题栏高度，而是读取原生桥接值 `window[gl].windowControlsTopInset`（必须是有限且≥0的数字）。取值优先级与兜底：

| 情形 | 顶部留白 |
| --- | --- |
| 原生注入 `windowControlsTopInset` | 按注入值 |
| 无原生值，surface=`full-app` | `28px` |
| 无原生值，surface=`thread` | `56px` |
| 其他 | `0` |

- 该值用于：Dock轨道 `paddingTop`、启动骨架轨道 `paddingTop`、独立线程/全屏页的 `--cvm-viewport-height` 计算，以及需要避让标题栏的浮层。
- 复刻建议：在壳内设置 `--muse-window-controls-inset`，默认 `28px`（全应用窗口）或 `56px`（独立会话窗口），并由原生窗口实际值覆写；标题栏拖拽区不能与按钮点击区重叠。

## 5. 布局：Windows永远走桌面版

源码中的桌面判定与移动端断点：

```js
function zS() { return document.documentElement.hasAttribute('data-hatch-windows-app'); }
var BS = zS()
  ? 'not all'
  : '(width < 768px), (height <= 500px) and (width < 1024px) and (pointer: coarse)';
```

`BS` 在Windows应用下变成永不匹配的 `not all`，因此移动端检测恒为false。CSS侧同样做了两套处理：

- 385条 `:where([data-hatch-windows-app] *)` 规则把所有 `md:` 桌面工具类无条件复制到Windows应用，不管窗口多窄都按 `md` 断点生效。
- 332条响应式媒体查询排除Windows应用选择器，避免窄窗口再套回移动端值。
- 直接覆盖只有2类：`[[data-hatch-windows-app]_&]:duration-150`（遮罩/弹窗过渡）与 `[[data-hatch-windows-app]_&]:min-w-0`（设置主面板）。

结果：**Windows桌面版即使把窗口缩到768px以下，也不会切换成手机顶栏/底栏/抽屉布局，始终保留左侧Dock+桌面三栏模式。**

### 5.1 桌面版与Web端关键差异

| 项 | Web端 | Windows桌面版 |
| --- | --- | --- |
| 窄屏布局 | `<768px`切移动端顶栏/底栏/Sheet | 禁用移动端检测，永远桌面布局 |
| Dock轨道宽 | 72px | **78px**（`width:78`，启动骨架 `embed-boot-rail` 同宽） |
| Dock顶部留白 | 0 | `windowControlsTopInset`（原生值，兜底28/56/0） |
| Dock头像槽 | `pt-4`区域 | 高 **72px**、`pt-4`，位于标题栏留白之下 |
| 字体 | 系统字体栈 | 本地 `Optimistic AI VF` / `Optimistic Mono VF` |
| 全屏遮罩/quick-search scrim | 源码类 `duration-1000` | 覆盖为 **150ms** |
| 设置主面板最小宽 | `min-w-[500px]` | `min-w-0` |
| 初始主题 | 页面令牌，支持浅/深 | 首帧读 `prefers-color-scheme`，原生 `setTheme()` 可再覆盖 |
| 默认聊天列最小宽 | 无Windows专属值 | `layout.minDefaultChatWidth=480`；右侧状态面板默认关闭 |

补充布局值：

- Dock容器：`data-hatch-dock-rail`，`relative flex h-full shrink-0 flex-col`，`width:78px`，`paddingTop:windowControlsTopInset`，右缘1px分隔线。
- Dock头像槽：`data-hatch-dock-avatar-slot`，`height:72px`、`pt-4`、`shrink-0`；聊天头像钮在这里。
- 启动骨架：`full-app` 时渲染78px左轨道，顶部留标题栏高度，首个占位槽72px，中间6个导航骨架垂直居中，底部125px区域`pb-1`。
- 设置窗口：Web端主内容区 `min-w-[500px]`，Windows app下 `min-w-0`，窗口可缩窄；设置关闭钮为28px高圆钮（`variant:elevated`）。
- 聊天三栏结构、280px会话侧栏、聊天列 `max-w-3xl`、右侧最小312px面板仍沿用 `app-layout.md`；Windows只是不触发移动端折叠。

## 6. 主题与颜色

- 核心颜色令牌与Web端一致：浅色底 `#fcfcfc`、次级面 `#f3f4f5`、主字 `#111112`、主操作蓝 `#0064d4`；深色底 `#181819`、面板 `#28292b`、主字 `#fff`、深色主操作蓝 `#1793ff`。完整表见 `tokens.md`。
- `<html>` 源码初始为 `class="dark antialiased"`，但首帧前内联脚本会读取 `matchMedia('(prefers-color-scheme: dark)')`，同时切换 `.dark` 与 `.light`，避免暗亮闪烁；原生后端的 `setTheme()` 与 `SeedThemePreferenceAsync` 可在加载后接管主题。
- 主题偏好支持 `system` / `light` / `dark`；强调色支持 `blue`、`green`、`red`、`purple`、`pink`、`orange`、`monochrome`（`data-accent-color`），通过 `hatch_theme` / `hatch_accent` URL参数或设置同步。
- 原生标题栏和Mica背景随主题切换颜色，避免标题栏与页面浅深不一致。
- **应用主题必须桥接到原生壳**（不是只改 Web CSS）：页面解析出最终主题（`system` 时按系统深浅解析）后立即调用原生桥接，例如 pywebview `js_api` 暴露 `set_theme('light'|'dark')`，宿主用 `DwmSetWindowAttribute` 写 `DWMWA_USE_IMMERSIVE_DARK_MODE`（20：深1/浅0）与 `DWMWA_SYSTEMBACKDROP_TYPE`（38：深2/浅1），窗口初始 `background_color` 也取 `#181819`/`#fcfcfc`，避免首帧白闪。若 WebView 宿主的系统主题回调会重刷标题栏，需将其重写为“重刷当前应用主题”，否则用户固定深/浅色时会被系统主题刷回去。

## 7. 组件与Windows设置项

- 桌面版没有另起按钮/输入框/气泡尺寸体系，`components.md` 的36/44px按钮、24/28/32/36px圆钮、22px气泡、32px输入胶囊、分段控件等全部适用。
- 设置弹窗是Web端同一套左导航+右侧内容面板；Windows专属分支集中在“通用”页：
  - **App behavior** 分组（`section` + 带分隔线的卡片）：`Run on startup` 行，副标题说明登录电脑后自动打开Muse，右侧开关 `h-5 w-9 rounded-full`（20×36px）；`Keep computer awake` 行，可选 `Working` / `Always` / `Off`；组织禁用开机启动时显示 `Your organization manages Run on startup.` 状态说明。
  - macOS专属的 `Show in menu bar`、`Show floating button` 行在Windows数据源中不返回，不会渲染。
  - 开机启动被系统拦截时提示 `Allow Muse to run on startup in Windows Settings.` 并提供 `Open Settings` 按钮，跳到Windows设置。
  - 通知关闭提示：`Notifications are turned off for Muse in Windows Settings.`；麦克风/位置等权限也提供跳转Windows设置的入口。
  - 设置导航含 `Keyboard shortcuts`（“键盘快捷键”，`hk:2nNVE2`），由宿主能力 `shortcutsAvailable` 决定是否显示；另有 `Computer use`、`Script access`、`File system access`、`Connectors`、`Devices`、`Voice` 等桌面相关入口。
- Windows专用文案存放于 `Embed\hatch\i18n\app\zh_CN.json`（537条应用专用文案）与主语言包 `Embed\hatch\i18n\zh_CN.json`；设置项同名文案在macOS/Windows之间通过 `device` 分支切换，不在JS里写死中文。

## 8. 动效

- 通用曲线与150/200/300ms时长、Dock图标180ms `ease-out` 入场、空间图标 `scale(1.15)` 150ms、任务行/气泡等动效全部沿用 `motion.md`。
- Windows专属动效覆盖：
  - 全屏遮罩、内容区对话框遮罩、`quick-search-scrim` 的动画/过渡时长统一覆盖为 **150ms**（选择器 `[[data-hatch-windows-app]_&]:duration-150`）。
  - Dock图标激活态 `transition-duration:.1s`；状态弹层背景淡出150ms `cubic-bezier(.4,0,.2,1)`；与Web端一致。
  - 减少动效：保留 `prefers-reduced-motion:reduce` 关闭Dock逐项入场和遮罩动画。
- 不使用移动端抽屉/底部弹层的500/300ms进出场；Windows窗口缩放和面板折叠走200ms `ease-in-out`。

## 9. 原生桥接与桌面能力（复刻可选）

`window[gl]` / `window.chrome.webview` 与页面交互的字段（来自6.22.0.0包内脚本）：

| 字段/通道 | 含义 |
| --- | --- |
| `window[gl].windowControlsTopInset` | 自定义标题栏顶部占位高度，页面读取后应用到Dock与全屏页 |
| `nativeDictation` | 是否启用原生语音听写（默认true，显示麦克风入口） |
| `nativeVoiceCall` / `webVoiceCallsDisabled` | 是否启用原生语音通话，或关闭Web通话入口 |
| `nativeActivationControls` | 启用原生激活/登录控制组件 |
| `nativeCvmPinChange` / `nativeCardFill` / `nativeAddCard` / `nativeWalletManagement` | 云端环境PIN、卡片填充、添加卡片与钱包管理等原生面板开关 |
| `layout.minDefaultChatWidth` / `layout.defaultFullChatStatusPanelOpen` | 聊天列最小默认宽480px；右侧状态面板默认收起 |
| `window.chrome.webview.postMessage` | 打开设置页（`openSettingsTab`）、触发壳快捷键（`museShellShortcut`）、Spaces流/地理/分享/控制台等消息 |
| `window.endoHatch.onHardwareVolumeKey` | 硬件音量键事件转交页面 |
| `hatch://`协议 | 连接器/OAuth回调唤起Muse；Toast通知点击通过COM激活器进入对应窗口 |

## 10. 复刻落地步骤

1. 先确定桌面受控布局：页面根节点在首帧前加 `data-hatch-windows-app`；只使用桌面结构，不引入 `<768px` 移动端切换。`assets/muse-kit.css` 的 `.md:*` 断点在Windows壳里要强制生效，或直接用桌面固定布局。
2. 设置标题栏：WinUI 3 / WPF / Electron/Tauri 自绘标题栏，`ExtendsContentIntoTitleBar`；读取或计算标题栏高度写入 `--muse-window-controls-inset`，全应用窗口默认28px、独立会话窗口56px。
3. 字体：声明 `data-hatch-windows-host`；按第3节三个 `@font-face` 或 `FontFace` 注册 `Optimistic AI VF`（400–600 normal、400 italic、display block）与 `Optimistic Mono VF`（300–800 normal、display swap）；没有字体文件时保留 `system-ui` 回退。
4. Dock：用 `assets/muse-windows.css` 的 `.muse-dock--windows` 或原站值：宽78px、`padding-top:var(--muse-window-controls-inset)`、头像槽高72px并内缩16px、右缘1px分隔线。
5. 设置面板：Windows下主内容区允许缩到 `min-width:0`；聊天列最小默认宽480px；右侧状态面板默认关闭。
6. 主题：首帧按系统深浅色初始化，之后允许设置页固定；标题栏/Mica背景同步主题；保留 `.dark`/`.light` 语义令牌。
7. 动效：全屏遮罩/scrim统一150ms，其余从 `motion.md` 的时长表取；为 `prefers-reduced-motion` 关动画。
8. 文案与控件：按钮仍按 `content-rules.md` 单行、短文案；Windows设置行沿用44–52px行高体系，开关20×36px，系统权限提示使用“打开Windows设置”而非macOS“打开系统设置”。

## 11. 自检清单

- [ ] 首帧前已加 `data-hatch-windows-app` 与 `data-hatch-windows-host`，没有先闪Web窄屏布局或系统字体。
- [ ] 窗口宽度缩到768px以下仍保持桌面Dock+三栏布局，没有切出手机底栏/Sheet。
- [ ] 标题栏留白读取 `windowControlsTopInset`；没有把28px/56px兜底写死成所有窗口通用值。
- [ ] Dock宽78px，头像槽高72px；不是Web的72px。
- [ ] 字体族为 `Optimistic AI VF` / `Optimistic Mono VF`，并提供 `system-ui`/`ui-monospace` 回退。
- [ ] 设置主面板在Windows下 `min-width:0`，聊天列最小默认宽480px。
- [ ] 全屏遮罩与quick-search scrim过渡150ms，没有沿用1000ms的Web类。
- [ ] 初始主题跟随系统 `prefers-color-scheme`，原生可切换浅/深；**应用内切换和系统主题变化都会通过原生桥接同步标题栏颜色，固定浅/深偏好不会被系统主题回调刷回；窗口首帧背景色与解析后的主题一致**。
- [ ] Windows设置页使用“打开Windows设置”文案；macOS专属菜单栏/悬浮按钮行不出现。
- [ ] 没有把包内字体文件或Meta商标图标直接打包进自己的项目。

## 12. 边界

- 本文件是 **6.22.0.0 静态基线 + 6.33.100.0 关键差异复核**，两次均为安装包静态源码结论，未在登录态下逐屏截图量测；原生标题栏实际像素高度由壳注入 `windowControlsTopInset`，文档只给兜底与布局用法。
- 6.33 复核范围仅限于 §13 列出的差异项（Dock、滚动条、分段控件、搜索胶囊、路由页吸顶页头、主题桥接与字体目录），不包含对 6.22 全部页面/弹层的重新逐项核对；不要把 6.33 复核表述成“6.33 全量实测”。
- 原生壳 XAML 内部的登录/首次引导/错误恢复页面（如“Muse 未加载 / 加载 Muse 时出错，请重试。”）属于WinUI原生界面，不在Web `Embed\hatch` 令牌体系内；本文件只覆盖登录后的Web主界面与壳层差异。
- 未覆盖：多显示器DPI缩放、Windows高对比度模式（forced-colors）、UIA 可访问名称与键盘导航、触摸板手势、托盘菜单、原生Toast样式、各Windows版本标题栏按钮实测差异。

<a id="6-33-recheck"></a>

## 13. 6.33 关键差异复核

复核日期：2026-12-19。对象：本机 `Facebook.Muse_6.33.100.0_x64__8xx8rvfyw5nnt` 安装包。方法：静态读取包内 `Embed\hatch\index.html`（自包含前端）、字体目录与相关资源；证据等级 C，不是登录态截图。

| 复核项 | 6.22 基线 | 6.33 复核结论 | 写回位置 |
| --- | --- | --- | --- |
| 安装包与运行架构 | `Facebook.Muse_6.22.0.0_x64__8xx8rvfyw5nnt`，WebView2 + WinUI 3 | 包名升到 `Facebook.Muse_6.33.100.0_x64__8xx8rvfyw5nnt`；前端仍自包含在 `Embed\hatch\index.html`，字体目录复核一致；未重做原生程序集全量比对 | 本文件 §1 |
| 窗口壳、标题栏、主题桥接 | WinUI `AppWindowTitleBar` 自绘、`windowControlsTopInset` 兜底、首帧 `prefers-color-scheme`、三态与原生主题同步 | 复核结论未变；`system`/`light`/`dark` 三态及切换时同步标题栏/窗口背景的规则保持一致 | 本文件 §4、§6、§9；`assets/muse-windows.css` |
| Dock 与锁定桌面布局 | 78px Dock、顶部72px槽位、禁用移动端断点、聊天列最小480px | 结论未变；Dock 项高 `clamp(32px, calc((100dvh - 304px)/9), 56px)`、gap 10px、可视图标底44px圆、底部工具区125px；hover/聚焦/激活统一 `fill-secondary` 200ms、按下100ms | `app-layout.md` §1；`assets/muse-windows.css` |
| Dock 图标动效 | 原站 Web 版 Dock 动效未逐图标反解 | 6.33 包内反解出语义化线性 Lottie：`chat/search/feed/ideas/goals/library/connections`，60fps 约0.85–1.08s，进入整行/聚焦触发，播放中不打断、切页不自动重播；整图标不做 scale 弹跳 | `motion.md` §3–§4；`SKILL.md` 速查 |
| 滚动条、分段滑块、搜索胶囊 | 首次解析以壳层与主要布局结论为主，未单列 | 6.33 复核补入桌面壳内与 Web 同源的细节：滚动条轨道16px透明、滑块12px内缩4px、`rounded-4`、`--scroll-thumb`，默认透明、容器 hover/聚焦显形；分段控件与搜索胶囊沿用对应组件规格 | `components.md` §4、§6、§9；`app-layout.md` §2 |
| 路由页 60px 吸顶页头 | 移动端路由页页头规则 | 标题滚动缩放（64px 内缩到24px）与背景层淡入规则保持，并入路由页文档 | `mobile-routes.md` §1；`motion.md` |
| 字体与回退 | `Optimistic AI VF` / `Optimistic Mono VF`，缺字体回退系统栈 | 复核字体目录与字体覆盖变量一致；字体文件仍不随本仓库分发 | 本文件 §3；`tokens.md` §4 |

未纳入 6.33 复核：UIA 可访问名称、Windows 高对比度模式、多显示器 DPI、托盘/Toast 菜单样式、原生 WinUI 登录/引导/错误恢复页，以及逐屏像素截图对比——这些仍是 §12 所列缺口。
# 文案与内容规则（生成界面的硬约束）

> **证据等级**：P（项目自定规范，不是 muse.ai 原站实测）。规则参考通用设计系统的取舍，落地检查由 `scripts/check_content_rules.py` 执行；证据分级定义见 [`evidence.md`](evidence.md)。

本文件是使用 `muse-ai-ui` 生成或改版界面时必须遵守的文案、按钮溢出和长内容布局规则。它不是 muse.ai 原站文案的实测记录；原站的组件尺寸、颜色、动效仍以 `tokens.md`、`components.md`、`mobile.md` 等实测文档为准。

优先级：用户明确要求的规则 > 本文件硬规则 > 组件示例文案。设计系统之间的做法会冲突（例如 Primer 禁止按钮折行，Carbon 允许按钮折行），本项目默认选择“按钮单行、放不下先改文案”的 Primer 路线，只有显式使用 `.muse-btn--wrap` 才进入 Carbon 式两行例外。

## 1. 按钮文案

- 只写“动词 + 对象”或单一动作，例如 `保存更改`、`新建目标`、`删除空间`、`继续`、`重试`。
- 中文目标 2–6 个字，硬上限 8 个字；英文目标 1–3 个词，硬上限 4 个词。
- 不写完整句子、不写解释、不写“点击这里”“请点击下方按钮”。
- 不用 `确定`、`OK`、`提交` 这类看不出后果的词；需要明确对象时写 `保存更改`、`删除空间`、`提交申请`。
- 英文用 sentence case：`Save changes`，不是 `Save Changes`；按钮标签不加句号。
- 一个按钮只做一件事，不写 `保存并发送并关闭`；需要多步时拆成按钮或改为菜单项。
- 危险操作：按钮只写动作，后果放在对话框标题和正文里。

| 场景 | 推荐文案 | 避免 |
| --- | --- | --- |
| 保存 | `保存更改` / `Save changes` | `点击这里保存所有更改` |
| 继续流程 | `继续` / `Continue` | `继续下一步操作` |
| 新建 | `新建目标` / `New goal` | `创建一个新的目标并开始追踪` |
| 删除确认 | 标题 `删除空间？`，按钮 `取消` / `删除` | 按钮写 `永久删除此空间中的所有文件` |
| 重试 | `重试` / `Retry` | `重新尝试刚才失败的操作` |
| 查看全部 | `查看全部` / `View all` | `查看更多全部内容` |
| 图标按钮 | `aria-label="关闭面板"` | 只有图标，无 `aria-label` |

说明：中文 7–8 个字或英文 4 个词算偏长，触发告警；超过 8 个汉字或 4 个英文词算违规。真正写代码时先改写文案，不要靠缩小字号或截断来硬塞。

## 2. 按钮默认单行，禁止自然折行

- `.muse-btn` 默认：`white-space: nowrap; flex-shrink: 0; max-width: 100%;`。
- 按钮内禁止用 `<br>` 手动换行，禁止全局写 `button { white-space: normal; }`。
- 主 CTA 禁止用 `text-overflow: ellipsis` 或 `overflow: hidden` 截断文案；列表/菜单里的次要按钮也尽量不截断，宁可缩文案。
- 放不下时按顺序处理：
  1. 缩短按钮文案，删掉解释性词语；
  2. 把原因、对象、后果移到标题、辅助文字、tooltip 或确认弹窗正文；
  3. 换成带 `aria-label` 的图标按钮，或收进“更多”菜单；
  4. 调整外层布局：按钮组换行、竖排或移动端通栏，而不是让按钮里的文字折行。

**显式例外：只有两类情况允许两行**

1. 移动端整宽主按钮在超窄屏（≤320px）下遇到不可缩短的本地化文案；
2. 产品明确选择 Carbon 风格，需要两行按钮而不是截断。

例外必须加 `.muse-btn--wrap`（或等效样式），使用 `min-height` + 上下内边距 + `text-wrap: balance`，不能固定高度裁切。示例：

```html
<button class="muse-btn muse-btn--lg muse-btn--block muse-btn--wrap">
  保存所有更改并继续
</button>
```

```css
.muse-btn { white-space: nowrap; flex-shrink: 0; max-width: 100%; }
.muse-btn--wrap {
  white-space: normal; height: auto; min-height: 36px;
  padding-block: 8px; line-height: 20px;
  text-wrap: balance; text-align: center;
}
.muse-btn--lg.muse-btn--wrap {
  min-height: 44px; padding-block: 10px; line-height: 22px;
}
```

禁止写法：

```css
button { white-space: normal; }                 /* 所有按钮都可能折行 */
.muse-btn { height: 36px; overflow: hidden; }   /* 两行文字会被硬切 */
.muse-btn__label { text-overflow: ellipsis; }   /* 主 CTA 截断 */
```

## 3. 标题、正文与辅助文字

| 层级 | 规则 | 长内容处理 |
| --- | --- | --- |
| 弹窗 / 抽屉标题 | 说清对象，例如 `删除空间`、`旁聊选项`；不加句号 | 单行省略，完整标题放正文第一句 |
| 页面 / 卡片标题 | 名词短语，中文建议 2–12 字 | 最多 2 行，用 `line-clamp-2`，不撑破卡片高度 |
| 列表项 / 任务标题 | 保留区分度最高的前缀 | 单行 `truncate`；hover/focus 显示 `title` 或 tooltip，点击进详情看全文 |
| 正文 / 聊天气泡 | 一句只讲一件事；中文避免连续长句 | 允许换行：`overflow-wrap: anywhere; min-width: 0;`；不裁切 |
| 辅助说明 | 12–14px、次文字色；补充条件、限制、后果 | 最多 2 行，超过就缩短或改成链接/详情 |
| 占位符 placeholder | 写简短提示或示例格式，如 `name@example.com`、`搜索对话…` | 单行；必须有可见 label 或 `aria-label`，placeholder 不能代替标签 |
| Toast / 状态提示 | 1–2 行，说明结果，必要时带一个短操作 | 不塞长段落；可操作项用 `撤销`、`重试`、`查看` |
| 错误提示 | 说清“发生了什么 + 下一步怎么办” | 放在出错字段旁边；提交失败时聚焦第一个错误；按钮写 `重试` |
| 空状态 | 标题 + 一句说明 + 一个主要动作 | 不写多段营销文案；没有下一步就给返回/创建入口 |

- 表单标签用短名词；说明与限制放在下方 helper text，不要全塞进 placeholder。
- 对话框：标题说对象，正文说后果，按钮只留动作。例如标题 `删除空间？`，正文 `空间中的文件和对话将一并删除，且无法恢复。`，按钮 `取消` / `删除`。
- 加载按钮保留原标签并显示 spinner，同时加 `aria-busy="true"`，不要改成 `正在保存请稍候...` 这种长句。Vercel Web Interface Guidelines 也要求加载状态保留原按钮标签。

## 4. 布局与溢出兜底

- Flex / Grid 里的文字容器都要有 `min-width: 0`；否则 `truncate`、`line-clamp`、`text-overflow` 经常不生效，还会把父容器撑宽。
- 按钮组用 `display: flex; flex-wrap: wrap; gap: 8px 12px;`；窄屏放不下时整组换行或改为竖排通栏，不要压缩按钮文字。
- 左右并排的操作区：主按钮 `flex-shrink: 0`，说明文字 `flex: 1; min-width: 0;`；不要让文字区抢走按钮的空间。
- 圆图标按钮的视觉尺寸保持实测的 24/28/32/36px，但触屏命中区要扩到至少 44×44px：优先加内边距或外层点击容器，空间不足时用 `.muse-hit-44` 伪元素扩区，并保证相邻按钮不重叠。
- 固定高度只用于单行标签；凡是设置 `line-clamp` 或允许两行的容器，都用 `min-height` + 内边距，不写死高度。
- 列表截断用 `truncate`，多行摘要用 `line-clamp-2` / `line-clamp-4`；不要用 `overflow: hidden` 裁掉没有省略号的半行文字。
- 数字对比用 `font-variant-numeric: tabular-nums`；日期、时间和数字用 `Intl.DateTimeFormat` / `Intl.NumberFormat`，不要手写固定格式。
- 国际化：英文、德文等通常比中文长 30%–40%，至少检查 320px 宽、390px 宽和 200% 浏览器缩放下的换行与截断。

`assets/muse-kit.css` 提供的辅助类：

- `.muse-btn--wrap`：显式允许按钮两行（例外场景）；
- `.muse-truncate`：单行省略，要求父级或自身 `min-width: 0`；
- `.muse-clamp-2` / `.muse-clamp-4`：多行截断；
- `.muse-hit-44`：粗指针设备下把命中区扩到 44×44px，视觉尺寸不变。

## 5. 常见错误速查

- ❌ `<button>点击保存并应用全部修改</button>` → 改成 `<button>保存更改</button>`，说明移出按钮。
- ❌ `<button>保存<br>并继续</button>` → 删除 `<br>`，缩短为 `保存并继续` 或拆成两步。
- ❌ `.muse-btn { white-space: normal }` → 默认必须 `nowrap`；两行只走 `.muse-btn--wrap`。
- ❌ 固定 `height: 36px` 配两行文字 → 改用 `min-height` + 上下内边距。
- ❌ 主 CTA 用省略号截断 → 改写文案或调整布局。
- ❌ 图标按钮没有 `aria-label` → 写明动作对象，如 `关闭面板`、`更多选项`。
- ❌ 把后果说明写进确认按钮 → 放到弹窗标题与正文。
- ✅ 标题说对象，正文说后果，按钮只留动作。
- ✅ 按钮组窄屏换行/竖排，不折按钮里的字。
- ✅ 长列表标题单行省略，详情页或 tooltip 给全文。

## 6. 自动检查与交付前自检

先跑确定性检查脚本（只依赖 Python 标准库，要求 Python 3.9+，已在 3.9/3.11/3.13 跑 CI）：

```bash
python scripts/check_content_rules.py assets/ path/to/your-page.html
python scripts/check_content_rules.py assets/ --json
python -m unittest discover -s tests -v
```

脚本会检查：

- `<button>`、`role="button"` 与 `input[type="button|submit|reset"]` 的 `<br>`；
- 按钮**可见文案**（`.sr-only`、`hidden`、`display:none`、`aria-hidden="true"` 等隐藏文本不计入）的中文字符数/英文词数（超过硬上限报 error，偏长报 warning）与句末标点；
- 可访问名称：缺文本时必须有非空 `aria-label` 或能解析到非空文本的 `aria-labelledby`；`title` 不再被当作名称；悬空/空 `aria-labelledby` 报 `ARIA_LABELLEDBY_DANGLING`；组件白名单类（整行/整卡片动作）仍先查名称，再豁免文案长度/`<br>`/截断规则；
- 按钮内联 `white-space: normal` 未声明 `.muse-btn--wrap`；
- 主 CTA（`.muse-btn--primary`、`.muse-invite__cta`）自身或内部子元素使用 `truncate`、`text-ellipsis`、`muse-truncate`、`line-clamp-*`、`muse-clamp-*`；`.muse-btn--lg` 与 `.muse-btn--block` 只是尺寸/布局修饰，不再单独当作主 CTA；
- `<img>` / `<input type="image">` 是否缺少 `alt` 属性（装饰图用 `alt=""`）；
- CSS 中 `.muse-btn` 基础选择器按源码顺序与 `!important` 计算后，最终生效的 `white-space` 必须为 `nowrap`；只看第一个匹配块会漏掉后续覆盖。

退出码与 JSON：

- `0`：检查完成，无生效 error（warning 和已豁免项允许）；
- `1`：存在生效 error；
- `2`：输入无效（路径不存在、扩展名不支持、空目录没有可检查文件）；即使同时传了有效目录也返回 `2`，有效目录仍会被检查并在 JSON 里列出；
- `--json` 输出包含 `schema_version`（当前 `2.0`）、`tool`（名称/版本/`supported_python`）、`ok`、`exit_code`、`files`、`invalid_inputs`、`errors`、`warnings`、`exempted` 与 `results`；`results[]` 每项含 `exempted` 与 `exemption_reason`。

行内豁免（必须写理由，报告仍会列出被豁免项，但不计入 error/warning）：

```html
<button class="muse-btn">这是固定品牌的长按钮 <!-- muse-check-ignore: BUTTON_LABEL_LONG | 品牌固定文案 --></button>
```

```css
.muse-btn { white-space: normal; } /* muse-check-ignore: CSS_NOWRAP | 反例演示 */
```

- 注释只作用于**同一源码行**上对应的规则 code，多个 code 用逗号分隔；`<button>` 多行时把注释写在开始标签所在行。
- 缺少 `| 理由` 不会生效，并额外报 `EXEMPTION_REASON_MISSING`；不要再通过往 `SKIP_COPY_CLASSES` 塞类名来扩大豁免范围。

测试与 CI：`tests/test_check_content_rules.py` 覆盖退出码矩阵、每个错误码的触发与不触发用例、CSS 反例、空标签、悬空 `aria-labelledby`、中英混排、隐藏文本与豁免；`.github/workflows/ci.yml` 在 Python 3.9/3.11/3.13 上跑样板检查与全部测试。

脚本不能替代视觉检查。交付前仍要过一遍：

- [ ] 所有按钮标签单行显示，没有 `<br>`、自然折行或固定高度裁切。
- [ ] 中文按钮 2–6 字、英文 1–3 词；没有超过 8 个汉字或 4 个英文词。
- [ ] 放不下时先缩短文案或移说明，没有截断主 CTA。
- [ ] 两行按钮只出现在显式 `.muse-btn--wrap` 的例外场景。
- [ ] 每个图标按钮都有可访问名称，触屏命中区不小于 44×44px。
- [ ] Flex 文字容器有 `min-width: 0`；按钮组在 320px 和 200% 缩放下不溢出。
- [ ] 错误、空状态、确认弹窗的文案都包含下一步或恢复路径。
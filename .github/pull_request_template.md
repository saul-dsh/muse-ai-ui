## 改动摘要

<!-- 这个 PR 改了什么、为什么改；对应哪个 Issue（如有）。 -->

## 类型

- [ ] 新版本差异 / 新采集数据
- [ ] 漏检规则或检查器修复
- [ ] 令牌 / CSS / dist 更新
- [ ] 文档 / 证据 / 覆盖率
- [ ] 样板 / Pages 演示
- [ ] 测试 / CI

## 证据信息

> 涉及界面数值、规则或覆盖矩阵的改动必填；仅 CI/拼写改动可写“N/A”。

- **Muse 版本 / 采集日期**：
- **平台与环境**（系统、浏览器/模拟器或安装包版本、视口、主题切换方式）：
- **证据等级**（A/B/C/D/P，逐项写明）： 
- **证据链接 / 选择器 / 包内路径**（仅脱敏内容，勿贴账号信息或原始快照）：

## 改动文件

<!-- 列出主要文件；生成文件请说明由哪个脚本重新生成。 -->

## 验证命令与结果

```text
$ python scripts/sync_tokens.py --check
...
$ python scripts/build_dist.py --check
...
$ python scripts/check_content_rules.py assets/ --json
...
$ python -m unittest discover -s tests -v
...
```

- [ ] `sync_tokens.py --check` 退出码 0
- [ ] `build_dist.py --check` 退出码 0
- [ ] `check_content_rules.py assets/ --json` 退出码 0（如涉及页面，另附 `path/to/page.html` 输出）
- [ ] `python -m unittest discover -s tests -v` 全部通过

## 交付检查清单

- [ ] 内容已脱敏：没有真实账号名、头像、邮箱、对话内容、Cookie、Token、原始 DOM 快照或 MSIX 二进制
- [ ] 未包含字体文件、图标源文件、Lottie 源文件、Logo、官方截图或品牌素材
- [ ] 未手改生成文件（`assets/muse-tokens.css`、`dist/*`、`TOKENS:*` 标记区块）；令牌只改 `tokens/tokens.json`
- [ ] 新增/修改的参考文档顶部有证据等级块并链接 `evidence.md`
- [ ] 同步更新 `README.md`、`README.zh-CN.md` 与 `SKILL.md`（如涉及命令、文件表或结构）
- [ ] 覆盖/等级变化已写入 `references/coverage.md` 与 `references/evidence.md`；未复核部分未升级等级
- [ ] 模拟结论与真机结论分栏；真机结果已回填 `references/mobile-device-checklist.md`（如适用）
- [ ] 用户可见变化已写入 `CHANGELOG.md`
- [ ] 规则脚本变化已同步 `tests/` 与 `references/content-rules.md` §6

## 备注 / 已知限制

<!-- 未完成项、未测平台、需要维护者确认的取舍。 -->
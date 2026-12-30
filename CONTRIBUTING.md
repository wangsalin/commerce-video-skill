# 参与贡献（Contributing）

感谢你对 `commerce-video-skill` 的兴趣，无论你是修一个小错别字、补一条平台合规词、适配 macOS/Linux 字体，还是接入新的视频模型适配器，都非常欢迎提交 Issue 或 Pull Request。

## 贡献原则

1. **事实优先** 样例数据和规则模板中不得编造未核实的商品参数、价格、销量或功效承诺，缺失信息统一保留 `unknown`。
2. **可验证门禁** 新增或修改规则时，优先同步补到 `scripts/validate_run.py` 与 `scripts/test_validate_negative.py`，让规范真正落地为确定性校验。
3. **零强制付费** 默认本地链路必须在不依赖付费 API 密钥的情况下可运行、可校验；外部付费接口统一走 `cost_quote.json` 报价确认机制。
4. **版权与合规** 不提交带版权争议的 BGM、未授权真人肖像/音色，也不包含任何 API Key 或本机隐私路径。

## 提交 PR 前请运行本地验证

```bash
python scripts/validate_run.py runs/olay
python scripts/validate_run.py runs/thermo-mug
python scripts/test_validate_negative.py
```

确保所有命令返回退出码 `0`，并且 `git diff` 中没有多余的临时渲染文件或绝对路径。

## 推荐认领方向

- `scripts/render_video.py` 支持 macOS / Linux 字体自动回退与关键数字高亮样式
- 新增视频模型生成适配器（统一读取 `storyboard.json` 与三图锁，支持按镜头重抽）
- 扩充 `references/compliance.md` 中的抖音 / TikTok Shop / 视频号 / 小红书最新审核细则
- 补充更多商品类目的匿名化试跑样例与负向测试用例

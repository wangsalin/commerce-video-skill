# commerce-video-skill 测试报告

## 结论

当前版本通过脚本级、端到端正向、负向门禁和成片参数回归。

## 已执行测试

| 测试 | 结果 | 证据 |
| --- | --- | --- |
| Python 脚本编译 | 通过 | `scripts/*.py` 逐文件 `py_compile` |
| OLAY 试跑校验 | 通过 | `runs/olay/validation_report.json` |
| 保温杯试跑校验 | 通过 | `runs/thermo-mug/validation_report.json` |
| 未知 claim 被脚本使用 | 正确失败 | `unknown claim used` |
| 封面文字与标题不一致 | 正确失败 | `cover text must equal title` |
| BGM 授权缺失 | 正确失败 | `BGM license missing` |
| 首 3 秒钩子超时 | 正确失败 | `hook scene exceeds first 3 seconds` |
| 思维导图静态检查 | 通过 | visualize static check |
| OLAY MP4 参数 | 通过 | 720×1280、18s、H.264 + AAC、-14.4 LUFS |
| 保温杯 MP4 参数 | 通过 | 720×1280、18s、H.264 + AAC、-14.5 LUFS |

## 已覆盖关键路径

- 事实账本来源与 unknown 门禁
- 单一 voice_id
- BGM manifest 与授权字段
- 15–20 秒试跑时长
- 9:16 输出
- 首 3 秒钩子
- 3–8 秒露品窗口
- 字幕文件和封面/标题一致性
- AI 生成标识
- 失败后确定性退出码

## 尚未自动化

- 商品图片是否与官方 Listing 像素级一致，需要人工或图像相似度复核
- 真人口型、音色听感、BGM 是否真的压在人声下方约 20%，需要人工听审或更完整的响度分析
- 平台后台实际发布、审核与转化表现未做线上验证
- 高分佣和热门排序目前有数据字段与评分框架，还没有接入联盟 API 或实时榜单

## 运行命令

```powershell
python commerce-video-skill/scripts/validate_run.py commerce-video-skill/runs/olay
python commerce-video-skill/scripts/validate_run.py commerce-video-skill/runs/thermo-mug
python commerce-video-skill/scripts/test_validate_negative.py
```

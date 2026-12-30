# Muse 导入说明

## 导入

将 `commerce-video-skill-muse.zip` 解压为一个独立 Skill 目录，并在 Muse 的 Skill/Agent Skill 管理入口导入该目录。Skill 根目录必须直接包含 `SKILL.md`。

## 使用

可直接给 Muse 这样的请求

```text
使用 $commerce-video-skill，把这个商品链接做成抖音带货短视频。先做事实账本和选品适配，再生成脚本、参考图绑定、统一音色、BGM、字幕、封面和发布物料。任何付费生成先报价。
```

也可以输入商品图片、Listing 或一句话商品描述。

## 目录

- `SKILL.md`，主流程和门禁
- `references/`，平台打法、钩子、声音、产品保真、成本和合规规则
- `scripts/`，本地渲染、锁图生成、验证和负向测试脚本
- `templates/`，声音、音频和报价模板
- `runs/olay/`，OLAY 试跑成片和过程账本
- `runs/thermo-mug/`，保温杯试跑成片和过程账本
- `TEST_REPORT.md`，测试结果与未验证项
- `agents/openai.yaml`，Muse/Codex 可发现的界面元数据

## 注意

当前试跑的 OLAY 和保温杯画面使用的是按已确认事实绘制的锁定卡。商品官方图检索到候选资源，但没有冒充成最终官方 Listing 原图。正式发布前要用真实商品图替换三图锁，并重新跑验证。

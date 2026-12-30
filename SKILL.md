---
name: commerce-video-skill
description: Build conversion-focused AI commerce short videos from a product link, listing, image set, or description. Use for Douyin first with TikTok Shop, WeChat Channels, and Xiaohongshu variants. Produces an evidence ledger, platform-specific hook/script/storyboard, locked voice and BGM plan, rendered 9:16 draft/final video, captions, cover copy, post metadata, and a validation report.
---

# 带货视频 Skill

你负责把商品事实变成可发布的短视频资产。默认用简体中文，抖音优先，同时为 TikTok Shop、视频号、小红书给出平台变体。

## 输入与交付

输入可以是商品链接、Listing、图片包、商品名或一句话描述。输出目录必须包含

- `product_ledger.json`，每条商品事实都带 `source`, `confidence`, `status`
- `selection_fit.json`，记录类目适配、退款风险与是否允许 AI 主演
- `hook_bank.json`，至少 6 个可替换钩子，标注公式、数字、冲突和禁用项
- `storyboard.json`，使用本 Skill 的中间格式
- `voice_profile.json` 与 `audio_manifest.json`，锁定音色、语速、BGM、响度和 ducking
- `draft.mp4` 或 `final.mp4`、`captions.srt`、`cover.png`、`publish_pack.json`
- `validation_report.json`，包含通过、失败、未验证和成本估算

## 总流程

详细思维导图与节点表见 `references/mindmap-flow.md`。

1. 收集证据。商品名、容量、材质、配方、规格、颜色、价格、销量、功效分别记录来源。未知字段保持 `unknown`，禁止补写。
2. 做选品适配。医学、保健、特殊化妆品、强色差/垂感/上脸效果、需要真实用户结果的品类进入人工复核。AI 主播只讲事实和可演示动作，关键结果用实拍或商品原图。
3. 生成钩子。前 3 秒只给停下来的理由，优先冲突、损失、尴尬、具体数字。第 3–8 秒露品并进入可见动作。禁用“大家好今天推荐一款”、品牌史、无数字的空泛品质和无理由喊低价。
4. 选一个核心成交卖点。把它绑定到看得见的动作演示。辅助卖点只用于信任，收尾给有理由的行动提示。
5. 锁声音。`voice_profile.json` 固定 voice_id、语言、语速、音高、情绪和发音词典。全片只允许一个主播音色。默认有 BGM，目标 BGM 约人声下 20%，最终响度约 `-14 LUFS`。ASMR 形态显式设置 `bgm.mode=none`，保留原声和拟音。
6. 先渲 480p 草稿，检查节奏、口播、露品、字幕和音轨。付费生成前先输出 `cost_quote.json`，包含单价、数量、总上限和是否需要确认。错段重抽，禁止整片回炉。
7. 后期字幕。视频模型不得画字。字幕白字黑描边，数字卖点亮黄放大不超过 6 字，避开小黄车安全区。封面主字必须与发布标题逐字一致并保留安全边距。
8. 生成平台物料。抖音偏剧情/UGC，TikTok Shop 偏像用户而不是广告，视频号强调人物信任，小红书强调精致种草。不要把同一个模板原样套四个平台。
9. 跑 `scripts/validate_run.py`。失败就修复再跑。未核实事实、极限词、功效承诺、价格、销量和受管制类目不得进入发布物料。

## 产品保真

优先准备三张锁图

1. 正面全景
2. 标签/泵头/材质细节
3. 手持比例图

每个生成镜头只喂一张产品参考图，附 `product_invariants` 与负向约束。禁止融化、乱码标签、多指、改变瓶型、增加或删除瓶数、自动生成价格和功效文字。AI 主播与真实商品特写混剪是默认安全路线。

## 声音规则

- 一个视频一个 voice_id，不能随机换音色。
- 每句 8–12 字，按呼吸分段，口播约 5.5–6.5 字/秒。
- 一镜约 2–3 秒，40 秒内不要让单一主播连续无画面变化。
- BGM 选专属或免版权素材，记录授权来源。
- 人声、BGM、SFX 合成后用 `ffmpeg loudnorm` 或同等工具校准并记录测量值。

## 平台门禁

- 抖音：发布包包含 AI 生成内容声明、营销属性和商品事实来源。
- TikTok Shop：AI/编辑内容必须与商品详情页一致，禁止改变外观、规格和性能，必要时主动标识。
- 视频号：不使用未授权真人脸和声音，情绪峰值前后挂车。
- 小红书：降低 AI 味，优先原图、实拍手部和精致构图。

## 何时调用外部生成

如果需要调用付费图片、视频、TTS 或音乐生成，先写 `cost_quote.json` 并在用户授权的上限内执行。没有授权就只做本地可发布草稿，不能假装已经完成付费生成。

## 参考文件

- `references/platform-playbook.md`，四平台打法和硬参数
- `references/hook-formulas.md`，钩子公式和脚本约束
- `references/sound-design.md`，音色锁定、BGM、SFX、响度和 ASMR
- `references/product-fidelity.md`，三图锁、物理不变量与高退款类目
- `references/storyboard-schema.md`，中间格式
- `references/cost-control.md`，报价与草稿优先
- `references/compliance.md`，AI 标识、极限词、功效与商品事实门禁
- `scripts/render_video.py`，本地渐变、字幕、BGM、人声合成管线
- `scripts/validate_run.py`，确定性校验与回归报告

## 最低验收

- 15–20 秒 9:16 抖音片有钩子、演示、BGM、统一音色、真实产品图、后期字幕和合规封面
- 第二个不同类目通过同一管线
- 过程账本可追溯，未知不讲，付费调用先报价


# 声音设计

## 默认配置

voice_id: zh_female_warm_01
language: zh-CN
speed: 1.0
pitch: 0
emotion: warm_conversational
bgm.mode: generated_or_licensed
bgm.gain_db: -18
bgm.ducking_db: -6
target_lufs: -14
true_peak_db: -1

人声是主角。BGM 通常在混音后比人声低约 20%，并对人声段做 ducking。统一一个 voice_id，禁止逐镜头随机音色。

ASMR 形态将 bgm.mode 设置为 none，只保留商品动作原声、手部声和轻拟音。

## 低成本实现

- 草稿可用本地音频占位与系统 TTS，但必须在账本中标注“草稿音色”。
- 最终生成可接入 TTS、配乐或音效提供方。调用前写报价。
- 合成后使用 ffmpeg loudnorm=I=-14:TP=-1:LRA=11，记录前后响度。
- 每个声音文件写入 audio_manifest.json，包含来源、授权、时长、采样率和目标音量。


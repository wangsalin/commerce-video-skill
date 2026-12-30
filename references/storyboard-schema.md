# storyboard.json schema

version: 1.0
platform: douyin
aspect_ratio: 9:16
fps: 30
duration_s: 18

场景字段包含 id、start、end、shot、visual、action、voice、caption、caption_style、product_ref、claim_ids、sfx。时长必须由场景 end-start 求和。字幕只来自 caption 字段，不能依赖视频模型生成字。


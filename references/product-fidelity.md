# 产品保真

## 三图锁

- front：正面全景，锁瓶型、瓶数、主色和标签布局
- detail：标签、泵头、材质或关键部位
- scale：手持比例或与常见物体的比例

每个生成镜头只喂一张产品参考图。product_invariants 必须包含已确认的物理事实。负向约束至少包含 melted, warped_label, extra_bottle, missing_bottle, garbled_text, extra_fingers, invented_price, invented_claim。

## 高退款适配

涉及肤色、身材、垂感、医学结果、强色差或真实用户结果的品类，不允许用 AI 画结果作为主要证据。使用实拍/原图/动作演示，并在 selection_fit.json 标注人工复核。


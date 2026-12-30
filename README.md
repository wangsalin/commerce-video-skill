# Commerce Video Skill（AI 带货短视频 Agent Skill）

面向抖音、TikTok Shop、视频号、小红书的证据驱动型 AI 带货短视频生产 Skill，把「选品判断 → 事实账本 → 钩子与分镜 → 产品保真 → 声音锁定与 BGM → 本地草稿渲染 → 确定性质检 → 发布物料」串成一套可复现、可扩展的工作流。

> **开源欢迎共建**：本项目以 MIT 协议开源，欢迎带货操盘手、AI 视频开发者和 Agent Skill 作者一起使用、提 Issue、修 Bug 和补齐模型/平台适配器。

## 为什么要做这个 Skill

AI 带货短视频最容易翻车的地方通常集中在四个环节，本 Skill 针对性做了结构化约束与脚本级校验。

| 常见痛点 | 本 Skill 的做法 |
| --- | --- |
| 缺 BGM、音色飘忽、人声与配乐打架 | 把声音当成一等公民，使用 `voice_profile.json` 锁定单一 `voice_id`，强制生成 `audio_manifest.json`（含免版权/原创 BGM 授权、约 20% 闪避与 `-14 LUFS` 响度校准，ASMR 需显式声明 `bgm.mode=none`） |
| 编造功效、乱报价格、触碰极限词导致下架或退货 | 建立 `product_ledger.json` 事实账本，每条卖点绑定 `source`、`confidence`、`status`，未知字段标记 `unknown` 并由校验脚本阻断进入口播与发布包 |
| 开头平淡无钩子、画面单调 AI 味重 | 内置多套钩子公式库，要求至少输出 6 个可替换钩子，前 3 秒给停留理由，第 3–8 秒露品，2–3 秒切镜，核心成交卖点只抓 1 个并绑定可见动作 |
| 产品外观变形、视频模型乱画字幕、烧钱返工 | 三图外观锁（正面全景 / 细节特写 / 手持比例图）单图喂入，禁止视频模型画字，字幕全部后期叠加；付费生成前必须先输出 `cost_quote.json` 报价并遵循 480p 草稿先洗分镜、错段重抽 |

## 工作流总览

```mermaid
flowchart LR
    A[商品输入 / 选品发现] --> B[事实账本 product_ledger.json]
    B --> C{选品适配门禁}
    C -->|人工复核 / 不适配| H[标红提示或转实拍路线]
    C -->|通过| D[卖点提炼 + 6+ 钩子候选]
    D --> E[分镜脚本 + 三图参考绑定]
    E --> F[声音锁定 voice_id + BGM + -14 LUFS]
    F --> G{付费生成报价门禁}
    G -->|本地草稿| K[480p / 本地合成草稿]
    G -->|已授权付费| L[外部视频模型分镜生成 + 错段重抽]
    K --> M[后期合成 字幕 / 封面 / 混音]
    L --> M
    M --> N[scripts/validate_run.py 确定性质检]
    N -->|通过| O[抖音 / TikTok Shop / 视频号 / 小红书发布包]
```

更详细的节点输入输出与 100 分制选品评分标准见 [`references/mindmap-flow.md`](references/mindmap-flow.md)。

## 适用平台与差异化规则

- **抖音（默认主平台）** 侧重产品口播、产品演示、UGC 种草与带货短剧，强调节奏、主动 AI 标识、小黄车字幕安全区与封面/标题逐字一致
- **TikTok Shop** 侧重去广告感、对镜头演示、开箱与 ASMR，支持快速批量换钩子对抗素材疲劳
- **视频号** 侧重人物信任与故事感，在情绪峰值前后挂车，禁止未授权真人脸与声音
- **小红书** 侧重精致种草与低 AI 味，优先原图、实拍手部和克制表达

具体平台硬参数见 [`references/platform-playbook.md`](references/platform-playbook.md)。

## 快速开始

### 1. 作为 Agent Skill 使用（Codex / Claude Code / Muse）

直接克隆仓库到你的 Skills 目录，或者按 [`MUSE_IMPORT.md`](MUSE_IMPORT.md) 导入 Muse。Skill 根目录必须保留 `SKILL.md`。

```bash
git clone https://github.com/wangsalin/commerce-video-skill.git
```

导入后可以直接向你的 Agent 发起如下指令：

```text
使用 $commerce-video-skill，把这个商品链接做成 15-20 秒抖音 9:16 带货短视频。
先整理事实账本和选品适配判断，再输出钩子候选、分镜脚本、三图锁、统一音色、BGM、后期字幕、封面和发布物料。
任何未核实的功效、价格、销量都标为 unknown，任何付费生成先给报价再执行。
```

### 2. 本地校验与复现样例

环境要求为 Python 3.10+、`ffmpeg`，以及用于本地草稿渲染的 `Pillow`、`numpy`、`edge-tts`。

```bash
# 验证两个内置试跑样例（应全部通过）
python scripts/validate_run.py runs/olay
python scripts/validate_run.py runs/thermo-mug

# 运行负向门禁测试（验证 4 类违规都能被稳定拦截）
python scripts/test_validate_negative.py
```

完整测试记录见 [`TEST_REPORT.md`](TEST_REPORT.md)。

## 目录结构

```text
commerce-video-skill/
├── SKILL.md                     # Skill 主入口、完整流程与硬性门禁
├── agents/openai.yaml           # Codex / Muse 界面元数据
├── references/                  # 分模块规则库
│   ├── mindmap-flow.md          # 端到端流程图、节点表与选品评分框架
│   ├── platform-playbook.md     # 抖音 / TikTok Shop / 视频号 / 小红书打法
│   ├── hook-formulas.md         # 钩子公式库与禁用开头清单
│   ├── sound-design.md          # 音色锁定、BGM 闪避与 -14 LUFS 规范
│   ├── product-fidelity.md      # 三图外观锁与负向约束
│   ├── storyboard-schema.md     # storyboard.json 中间格式定义
│   ├── cost-control.md          # 480p 草稿先洗与付费报价门禁
│   └── compliance.md            # AI 标识、敏感词与受管制类目门禁
├── scripts/
│   ├── render_video.py          # 本地 9:16 草稿合成脚本（配音 + 原创合成 BGM + 字幕 + 响度校准）
│   ├── make_lock_cards.py       # 事实驱动的参考锁定卡生成工具
│   ├── validate_run.py          # 确定性成片与物料质检脚本
│   └── test_validate_negative.py # 负向回归测试脚本
├── templates/                   # voice_profile / audio_manifest / cost_quote 模板
├── runs/
│   ├── olay/                    # 样例 1：OLAY 精华沐浴露双瓶（18s 9:16，-14.4 LUFS）
│   └── thermo-mug/              # 样例 2：不锈钢保温杯（18s 9:16，-14.5 LUFS）
├── MUSE_IMPORT.md               # Muse 导入与使用指南
├── TEST_REPORT.md               # 实测与回归报告
└── CONTRIBUTING.md              # 贡献指南与 Roadmap
```

## 当前边界与坦诚说明

- 内置的两个试跑样例（`runs/olay`、`runs/thermo-mug`）使用基于已核实商品事实绘制的锁定参考卡和本地合成草稿，用来验证整条流程、声音管线与门禁脚本，**不代表真实官方商详图或付费视频模型成片**。正式投放前请替换为商品官方实拍图并做人工核验。
- `scripts/render_video.py` 目前默认读取 Windows 字体路径（`NotoSansSC-VF.ttf`、`Dengb.ttf`），在 macOS / Linux 下需要改为本机中文字体。
- 付费视频模型调用、联盟实时选品榜单接口、平台自动发布目前作为可选外部集成接口预留，本仓库默认零付费即可跑通本地草稿与质检。

## 欢迎一起完善（Roadmap / Help Wanted）

如果你也在做 AI 带货短视频或 Agent Skill，非常欢迎认领以下方向提 Issue 或 PR，详见 [`CONTRIBUTING.md`](CONTRIBUTING.md)：

- **跨平台字体与渲染增强** 为 `scripts/render_video.py` 增加 macOS / Linux 自动字体检测、亮黄数字卖点关键词高亮与安全区可视化检查
- **视频模型适配器** 接入即梦 / 可灵 / Runway / Veo / Wan 等主流视频模型的标准 adapter，支持 `480p` 洗分镜与单镜重抽
- **商品保真自动质检** 引入图像相似度、瓶身标签 OCR 校验，自动比对生成帧与三图锁的一致性
- **声音与混音升级** 接入更丰富的免版权 BGM / ASMR 音效库，以及基于真实人声包络的动态 ducking 校验
- **合规选品数据源** 接入公开可授权的电商 Listing 解析器与高分佣选品评分数据模板
- **多品类实战样例** 补充服饰、食品、家居、3C、美妆个护等类目的脱敏样例与合规词库

## 致谢与思路来源

本 Skill 在设计过程中吸收并整合了社区多个优秀开源项目的方法论，特此致谢：

- [AllenZhan0707/douyin-ai-commerce-skill](https://github.com/AllenZhan0707/douyin-ai-commerce-skill)（MIT） 三级卖点分层、钩子公式、分级露品与先算账再跑草稿的思路
- [Ayanlin1688/muse-Tiktok-Skill](https://github.com/Ayanlin1688/muse-Tiktok-Skill)（MIT） 产品物理不变量锁、口播逐句证据矩阵与确定性校验/回归测试方法
- [xianyu110/ecommerce-video-skills](https://github.com/xianyu110/ecommerce-video-skills)（MIT） 本地成片流水线、BGM 闪避、响度标准化与 `storyboard.json` 中间格式

## 开源协议

本项目基于 [MIT License](LICENSE) 开源，欢迎自由使用、修改、二次分发并在你的工作流中落地。

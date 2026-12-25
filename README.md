# TVC-SKILL (`tvc-skill`)

可复用、可扩展的 **AI 商业品牌 TVC 大片制作 Skill**（基线版本：`v1.0.0`）。

基于 **「4K 静帧锁品牌 + Google Flow (Veo 3.1 Fast) 拍 5 段 2 秒肉片并白薅原生音效 + 代码精确合片（Remotion / FFmpeg，0 AE）」** 的三层混合管线，固化物理底线与三道防翻车质检闸门，同时支持通过可插拔剪辑包（`pack_01` / `pack_02` / `pack_03`...）持续扩充新爆款节奏。

> 方法论灵感来源与致谢：[@369Serena（Serena 木瓜）](https://x.com/369Serena/status/2129845197198827522)《真干货 | Gemini 4 Neon + Google Flow，一键搞定 TVC 品牌大片》实践总结，并在此基础上工程化封装为标准 Antigravity Skill 与可执行质检脚本套件。

---

## 核心架构：1 个共享底座 + N 套可插拔剪辑包 + 3 道防翻车闸门

```text
TVC-SKILL/
├── SKILL.md                                  # 单一总控入口（YAML Frontmatter + 5 阶段 SOP）
├── references/                               # 共享底座（全品类共用，绝不写死配色/字体/版式）
│   ├── physics-and-texture-spec.md           # 四级质地速查表、干态/反差底/卫生红线、90° 满版俯拍标尺
│   ├── flow-prompt-guide.md                  # 流体/干态/固态/烘焙分镜隔离 Prompt 公式与风险并发策略
│   ├── quality-gates.md                      # 三道防翻车闸门（每关轻快模型独立盲审，最多返修 1 轮）
│   ├── prompt-templates.md                   # 5 套可直接复用的实战指令模板
│   └── custom-overrides.md                   # 个人字体目录、BGM 库与迭代偏好覆写
├── packs/                                    # 可插拔剪辑包目录（持续扩容不越改越乱）
│   ├── registry.json                         # 剪辑包路由注册表
│   ├── PACK_SPEC.md                          # 新增 pack_02 / pack_03 的两步扩包规范
│   └── pack_01_eight_act_fastcut/            # 1 号包：22.68s · 50fps · 八幕高能快剪模板
│       ├── pack.json                         # 机器可读时间轴、4 处极简转场、5 个 Veo 槽位定义
│       ├── blueprint.md                      # 逐幕分镜与 70%/30% 分工蓝图
│       └── brand_config.schema.json          # 完全品牌中立的配置 Schema（杜绝旧品牌残留）
├── scripts/                                  # 开箱即用的 Python / Shell 质检与拆片工具
│   ├── install-local.sh                      # 一键软链接安装到本机 ~/.gemini/config/skills/tvc-skill
│   ├── extract_storyboard.py                 # Step 1：抽帧生成 9 镜分镜总览 + 转场逐帧放大图
│   ├── make_font_specimen.py                 # Step 2：0 积分生成 6–8 款本机字体同屏对比卡
│   ├── check_cutout_edges.py                 # Step 2：0 积分深暗底抠图白边 & 抠穿质检图
│   ├── audit_veo_12frames.py                 # Step 4：Veo 8 秒原片均匀抽 12 帧（可选并排前景真品图）
│   ├── inspect_audio_purity.py               # Step 4：分析 Veo 音轨纯净度、筛掉误入钢琴声并导出纯净 WAV 拟音
│   ├── make_nine_grid.py                     # Step 4：导出 9 宫格全片终审预览图
│   └── lint_project.py                       # Step 4：0.5 秒机检（旧品牌残留扫描、文件缺失、对比度校验、扩包自检）
├── CHANGELOG.md
└── README.md
```

---

## 环境依赖（供 `scripts/` 使用）

- **Python 3.9+** + **Pillow** (`pip install pillow`)
- **FFmpeg & FFprobe** (`brew install ffmpeg`)
- （可选）**Node.js 18+ / Remotion** 用于代码化合片渲染

---

## 快速安装（Antigravity）

```bash
git clone https://github.com/ShanHuiSir/TVC-SKILL.git
cd TVC-SKILL
bash scripts/install-local.sh
```

执行后会自动建立软链接 `~/.gemini/config/skills/tvc-skill -> <本仓库目录>`，新开 Antigravity 对话即可自动识别 `tvc-skill`。

---

## 一句话调用示例

- **直接做一支新品牌商业大片**：
  > 「用 `tvc-skill` 按 `pack_01`，帮【品牌名】新品「SKU 1 × SKU 2」做一条 9:16 商业大片。进 Google Flow 烧积分前先完成官网核查、字体样张卡、深暗底抠图检查和 Gate 1 盲审。」
- **逐帧拆解刷到的爆款广告**：
  > 「用 `tvc-skill` 对 `/path/to/ref.mp4` 做逐帧拆解，先只输出 9 镜总览、转场分析和分镜替换表，暂不生成视频。」
- **扩充新爆款风格为 `pack_02`**：
  > 「按 `packs/PACK_SPEC.md` 把刚分析完的新参考片封装成品牌中立的 `pack_02`，注册进 `packs/registry.json` 并运行 `scripts/lint_project.py --check-pack` 自检。」

---

## 如何在本机持续迭代并同步 GitHub

由于本地通过软链接挂载到 `~/.gemini/config/skills/tvc-skill`，直接修改仓库内的文档、剪辑包或脚本会在下一次对话中**即时生效**：

```bash
git add -A
git commit -m "feat: add pack_02 cinematic slow-motion template"
git tag -a v1.1.0 -m "Add pack_02 and refine audio purity thresholds"
git push origin main --tags
```

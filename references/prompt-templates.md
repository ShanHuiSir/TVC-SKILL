# Ready-to-Copy Prompt Templates

User-facing and agent-facing prompts distilled from real multi-brand commercial TVC runs.

---

## Prompt #1 — Frame-by-Frame Reference Video Breakdown (Stage 1)

```text
这是我保存的一条商业参考视频：[拖入视频或粘贴本地路径]。
先只分析、暂不生成视频，请使用 tvc-skill 帮我做一次完整的逐帧拆解：

1. 抽帧拼出「全片分镜总览图」和「关键转场逐帧放大图」，标出每一幕的起止时间与帧号。
2. 拆解全片一共分几幕、每幕在干什么、用了什么转场（硬切/擦除/换杯/模糊）以及原片制作方式。
3. 明确三层分工：哪些镜头用 Google Flow（Veo 3.1 Fast）拍高速流体/微距，哪些镜头用 4K 静帧抠图 + 代码合成保住 Logo 和排版零变形。
4. 如果我要套用这套结构，给「[目标品牌 + SKU 1 × SKU 2]」做一支质感更高的商业片，请给我对应的分镜替换表。
```

---

## Prompt #2 — Brand Kickoff, 0-Credit Visual Lock & Revision (Stage 2)

```text
【开工定调】
用 tvc-skill 按 pack_01（8 幕快剪结构），给「[品牌名] + [SKU 1 × SKU 2]」做一支 9:16 商业大片（不用 AE，4K 静帧 + Google Flow Veo 3.1 + 代码合片）。
进 Google Flow 烧视频积分前，请先做完这 3 件事给我确认：
1. 查官网核实两款产品的真实配料、物理形态（饮品/固体甜品/烘焙/跨品类）和官方海报色盘，严禁照搬原片颜色。
2. 用本次产品标题生成一张 6–8 款字体的对比样张图；生成双杯/产品静帧与 90° 满版俯拍桌面，并把抠图铺在纯深暗底上给我验白边。
3. 列出 8 幕文案和 5 段 Google Flow 英文提示词草案，走完 Gate 1 盲审确认没跑偏再开拍。

【看图纠偏话术（初版不对味时直接发）】
第 [X] 幕的色调/形态不对，受参考片影响太重了。请重新核实「[产品名]」的真实成分和官网海报风格，换回真实色盘与质地档位；字体参考品牌官网再修长高级一点，先出新版静态预览给我看。
```

---

## Prompt #3 — Browser-Automated Google Flow Shoot (Stage 3)

```text
静态预览和 5 段英文提示词已确认。请帮我用内置浏览器打开 https://flow.google.com/（如果未登录请先暂停等我登好），然后按 tvc-skill 规范全自动生成并下载 5 段 Veo 3.1 Fast 素材：
- 按风险设定并发条数（纯液体/干豆 x1；刀切/勺挖/手套交互 x2–x3）；
- 特殊造型成品强制走首帧图生视频（I2V）；
- S3–S5 用 9:16，S6 上半屏用 16:9；
- 每段英文词末尾带纯净干态 ASMR 控音后缀（严禁配乐/钢琴/人声）。
```

---

## Prompt #4 — 12-Frame Audit, Foley Mix & Code Assembly (Stage 4)

```text
5 段 Google Flow 视频已下载在本地，请按 tvc-skill 完成验片和最终代码合片（不用 AE）：
1. 对每段视频均匀抽 12 帧拼图（并对照前景真品图），自动挑出最稳、零穿帮的 ~2 秒窗口，后半段变形直接代码截断（0 积分救片）。
2. 提取 5 段原声并鉴纯，剔除混入杂音/钢琴声的轨道，只保留纯净水花/奶浪/咔嚓音效，与 BGM（[拖入 .mp3，或写“按参考片节奏配一首轻快免版权商业音乐，先给我试听 20 秒高潮小样”]）按鼓点混音。
3. 跑完 Gate 3 机检（清理旧品牌残留 + 对比度校验）并先输出 1 张 9 宫格全片预览图给我确认，无误后再导出 1080×1920、50fps 终版 mp4。
```

---

## Prompt #5 — Expand New Viral Style into `pack_0N` (2-Step Pack Expansion)

```text
【第 1 步：只分析不改 Skill】
帮我用 tvc-skill 逐帧分析这条新参考片（[路径]），拆出幕数、节奏、时长、转场和三层分工，评估是否适合做成新剪辑包，先只输出分析报告，暂不修改 Skill 文件。

【第 2 步：注册新剪辑包并自检】
按 packs/PACK_SPEC.md 的扩包规范，把刚才分析的风格做成完全品牌中立的 pack_02（放入 packs/pack_02_<slug>/ 并注册进 packs/registry.json），改完跑一遍自检验证无旧品牌残留。
```

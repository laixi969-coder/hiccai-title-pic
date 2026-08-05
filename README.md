<div align="center">

# Wenrouhu Design

### 把标题、产品和品牌气质，做成一张真正能定调的提案封面。

一个为 **Codex** 打造的商业封面生成 Skill。给出必须原样保留的主标题，以及品牌、产品或营销主题，<br>
它会统一设计主体、构图、字体、色彩与光线，直接生成 **1920 × 1080 PNG 商业 Key Visual / PPT 封面**。

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111111?style=for-the-badge)](#安装)
[![Output](https://img.shields.io/badge/OUTPUT-1920%C3%971080_PNG-EA3323?style=for-the-badge)](#它会做什么)
[![One Pass](https://img.shields.io/badge/WORKFLOW-ONE_PASS-2357FF?style=for-the-badge)](#设计方法)

</div>

![Wenrouhu Design — NIKE 玩心上场](./examples/NIKE玩心上场2026潮流运动营销手册-cover.png)

## 它不是给背景图加一个标题

`wenrouhu-design` 会先找到品牌或产品最有识别度的视觉特征，再把它变成整张画面的核心装置。

标题不是最后贴上去的标签，而是从一开始就与主体、空间、光线和景深共同设计。最终画面更接近真正的商业主视觉，而不是一张套好版式的 PPT 模板：

- 品牌发布会的主视觉
- 广告 campaign 的 Key Visual
- 产品上市或联名方案封面
- 营销提案的第一张“定调页”

## 作品画廊

所有案例均由本 Skill 的视觉系统生成，并统一输出为 1920 × 1080 PNG。

<table>
  <tr>
    <td width="50%">
      <img src="./examples/可口可乐26年夏季营销手册-cover-v2.png" alt="可口可乐 26 年夏季营销手册 v2">
      <br><sub><b>可口可乐｜26 年夏季营销手册 · V2</b></sub>
    </td>
    <td width="50%">
      <img src="./examples/SPALDING热力开场2026篮球营销手册-cover.png" alt="SPALDING 热力开场 2026 篮球营销手册">
      <br><sub><b>SPALDING｜热力开场 2026</b></sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="./examples/XiaomiSU7驭风热境2026性能营销手册-cover.png" alt="Xiaomi SU7 驭风热境 2026 性能营销手册">
      <br><sub><b>Xiaomi SU7｜驭风热境 2026</b></sub>
    </td>
    <td width="50%">
      <img src="./examples/adidas花开主场2026球衣营销手册-cover.png" alt="adidas 花开主场 2026 球衣营销手册">
      <br><sub><b>adidas｜花开主场 2026</b></sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="./examples/POP-MART-x-CRYBABY联名营销手册-cover.png" alt="POP MART x CRYBABY 联名营销手册">
      <br><sub><b>POP MART × CRYBABY｜联名营销手册</b></sub>
    </td>
    <td width="50%">
      <img src="./examples/POPMART26年夏季营销手册-cover.png" alt="POP MART 26 年夏季营销手册">
      <br><sub><b>POP MART｜26 年夏季营销手册</b></sub>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="./examples/Nike-BTS世界巡演专属联名-cover.png" alt="Nike BTS 世界巡演专属联名">
      <br><sub><b>Nike × BTS｜世界巡演专属联名</b></sub>
    </td>
    <td width="50%">
      <img src="./examples/可口可乐26年夏季营销手册-cover.png" alt="可口可乐 26 年夏季营销手册">
      <br><sub><b>可口可乐｜26 年夏季营销手册 · V1</b></sub>
    </td>
  </tr>
</table>

## 它会做什么

| 输入 | 输出 |
| --- | --- |
| 一句必须原样保留的主标题 | 默认交付 1 张可直接使用的完整封面 |
| 一段品牌、产品或营销主题 | 1920 × 1080、16:9、PNG |
| 可选的产品 / 包装参考图 | 与真实产品身份一致或概念化的主体视觉 |
| 可选的视觉方向参考图 | 自动选择原产品锁定、高保真、混合、仅产品或规则优先模式 |
| 可选的 Logo 文件 | 在画面中小尺寸使用；未提供时不生成 |
| 可选的媒介偏好 | 商业摄影、写实产品渲染、插画、3D 或拼贴 |
| 明确要求文字版与无文字版 | 交付来自同一视觉母版、画面一致的两张 PNG |

这个 Skill 特别在意六件事：

1. **标题是画面的一部分**

   不改字、不改顺序，不把标题当成后贴上去的标签。

2. **每张图只有一个核心视觉动作**

   从产品轮廓、材质、包装结构或消费动作中提取一个核心视觉装置，避免无意义堆料。

3. **画面必须有三层景深**

   背景氛围、图形与文字中层、主体前景互相穿插，形成真正的商业 KV 空间感。

4. **结果必须可以交付**

   输出会经过确定性的居中裁切与尺寸校验，最终固定为 1920 × 1080 PNG。

5. **参考图会按角色使用**

   成熟参考图可以高保真沿用构图、机位、配色、光线、材质效果和字体节奏；产品记录图
   则只负责身份还原。判断确实有歧义时，才会询问一次。

6. **成片质感会按品类选择**

   标题颜色会在纯白、暖米白和近黑之间自适应。运动、潮流、户外与青年文化画面可使用
   淡淡胶片颗粒、轻微空气雾化或克制高光晕染，同时保持标题、Logo 和关键主体细节锐利。

## 安装

使用 [skills](https://github.com/vercel-labs/skills) 安装：

```bash
npx skills add hu15998866524-dev/wenrouhu-design --yes --global
```

安装完成后，重新打开 Codex 或开始一个新任务。

图片标准化脚本使用 Pillow。首次安装时再执行：

```bash
python3 -m pip install -r ~/.codex/skills/wenrouhu-design/requirements.txt
```

也可以手动克隆到 Codex Skills 目录：

```bash
git clone https://github.com/hu15998866524-dev/wenrouhu-design.git \
  ~/.codex/skills/wenrouhu-design
```

## 怎么用

在 Codex 中直接说：

```text
使用 $wenrouhu-design

主标题：NIKE玩心上场2026潮流运动营销手册
主题：以潮流足球与玩心文化为核心，做一张年轻、热烈、有速度感的营销提案封面。
媒介：3D 商业广告视觉
```

如果涉及真实品牌或真实产品，建议同时说明：

- 是否必须忠实还原真实产品 / 包装
- 是否可以使用概念化产品视觉
- 参考图主要用于产品身份，还是希望沿用整体视觉效果
- 是否有可提供的产品、包装、视觉方向或 Logo 参考图

输入明确后，Skill 会直接生成，不会先让你审批一轮提示词。

## 设计方法

每次生成都会遵循同一条视觉推导链：

```text
参考图角色判断
        ↓
品牌 / 产品代码
        ↓
一个专属空间装置
        ↓
一种主构图
        ↓
背景氛围 + 字体图形 + 主体前景
        ↓
标题颜色 + 成片颗粒 / 雾化质感
        ↓
单次生成完整封面
        ↓
1920 × 1080 PNG 校验
```

内置四种主构图，会根据主题只选择其中一种：

- **左标题 / 右主体**：适合传承、文化、工艺与高端产品
- **中央纪念碑式主体**：适合新品、性能与高能量 campaign
- **手部互动体验**：适合开瓶、品尝、握持、服务与开箱
- **人物情绪主导**：适合生活方式、社交、快乐与消费者表达

当用户提供成熟视觉参考时，Skill 会先选择一种参考模式：

- **原产品锁定**：明确要求原素材不变时，完整保留产品像素
- **高保真视觉**：整体艺术指导优先
- **混合模式**：同时保留产品身份与关键视觉效果
- **仅产品参考**：只还原产品，重新设计画面
- **规则优先**：参考图不适合时回到默认视觉体系

完整设计规范见 [`references/visual-system.md`](./references/visual-system.md)。

## Skill 结构

```text
wenrouhu-design/
├── SKILL.md
├── README.md
├── agents/
│   └── openai.yaml
├── examples/
│   └── 9 张 1920×1080 案例图
├── references/
│   ├── visual-system.md
│   └── reference-library.md
├── requirements.txt
└── scripts/
    ├── normalize_cover.py
    └── verify_text_pair.py
```

## 明确边界

- 默认只交付一张最终封面；只有用户明确要求时，才交付匹配的文字版与无文字版。
- 输出是扁平 PNG，不生成可编辑文字、分层源文件或 PPTX。
- 不适用于缺少品牌 / 产品 / 营销目的的普通企业汇报、数据报告或年报封面。
- 未提供 Logo 文件时，不主动生成或仿造品牌 Logo。
- 首次生成若出现文字或视觉瑕疵，会如实说明，由用户决定是否再生成。

## 关于案例与商标

仓库中的品牌案例用于展示 Skill 的概念视觉能力，不代表相关品牌的官方项目、授权合作或商业背书。品牌名称、商标与产品外观的权利归各自权利人所有；将生成结果用于公开或商业场景前，请自行确认素材、肖像与商标授权。

---

<div align="center">

**Make the first slide impossible to ignore.**

如果它帮你做出了一张好封面，欢迎点一个 ⭐。

</div>

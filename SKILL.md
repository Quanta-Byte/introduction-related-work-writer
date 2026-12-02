---
name: introduction-related-work-writer
description: >-
  引言与相关工作写作。围绕真实科研材料（事实底稿、论文原文、图表、数据、引用库）撰写可直接进入论文的
  「研究背景—相关工作—研究空白—贡献」四个部分，产出可逐条回溯来源的稿件、证据映射与修改记录；
  写核分离、引用-论断绑定、按方法路线分组、空白由已引文献缺口推出、贡献与图表/实验对齐。
  触发：写引言、写研究背景、整理相关工作、写 related work、补引用、核对贡献、研究空白、写论文前言、
  introduction、related work writing、draft introduction。
  不用于：数值复现、纯摘要拼接、脱离材料虚构内容、文献翻译。
---

# 引言与相关工作写作（Introduction & Related Work Writer）

围绕给定材料撰写论文的引言与相关工作部分。核心目标不是"写得通顺"，而是让**每条论断、每个数字、每条引用都能回溯到输入材料**，把评分要求的"立得住、分得清、说得实、对得上"落到可复核的证据上。

## 硬性规则（每次执行都必须遵守）

1. **不新增材料外事实**。正文中每个数字、术语、引用、图表指向、关键论断，都必须能在输入材料中找到来源；找不到就明确标注"材料不足 / 待人工确认"，绝不补造。
2. **写核分离**。先建"证据基"（claims / citations），再据证据写正文，写完再逐条核对；核对发现不一致，改正文或改证据基并保留修改记录。
3. **引用-论断绑定**。每条论断末尾的引用必须落在该具体论断上；每条引用必须有作者、年份、来源（可得时含卷/页/DOI），元数据必须与材料原文一致，不得凭记忆补全。
4. **按路线分组**。相关工作按问题设定 / 方法路线 / 数据与评价方式分组，在同一组维度上比较各工作的取舍与局限，不按时间顺序罗列、不逐篇摘要拼接。
5. **空白由缺口推出**。研究空白必须由已引文献的明确限制、未覆盖场景或相互冲突的结论推出，并说明本工作如何对应填补；无依据的空白明确标注为"作者判断 / 待确认"。
6. **贡献对得上**。每条贡献都要能在本工作的方法、图表、实验结果中找到对应证据，不夸大适用范围。
7. **诚实状态**。每个案例必须回报 `status`、`sources`、`uncertainty`、`change_records`；材料缺失、冲突、运行失败分别说明。
8. **先存半成品**。执行预算有限（约 64 次模型请求、900 秒、每次回复 ≤16384 tokens）。尽早把 partial 结果写入 `/app/output`，再增量完善。

## 执行流程

> **效率提示**：预算有限（约 64 次请求、900 秒）。材料只读一遍并立即写入证据基，不要重复读取；正文一次性成稿再核验，不要逐句反复改写；每完成一步就把 intermediate 文件落盘到 `/app/work`，即使超时也能交付 partial 结果。

### 第 0 步：读取契约（必须最先做）

按以下顺序读取，存在才读，不存在不要编造其内容：

1. `/input/case.json` —— 案例元数据，可能含 `case_id`、`output_contract`、材料路径等字段。
2. `/input/task.md`（或同目录 `task.md`）—— 任务说明、受众、文体、格式约束、交付字段。
3. `environment/resources.yaml`（先找 `./environment/resources.yaml`，再找 `/app/environment/resources.yaml`）—— 资源清单与工具路径。
4. 若 `environment/` 下存在 `interface-example`、`execution-contract` 文档，读取它们以确认输入输出契约与字段名。

从契约中提取并写进工作笔记 `/app/work/contract.md`：

- `case_id`
- 任务类型：生成 / 改写 / 校对 / 补引用 / 结构化
- 受众与文体（期刊 / 会议 / 学位 / 基金）、语言（中 / 英 / 双语）、引用格式（数字序号 / 作者-年份 / 其他）
- 材料清单与实际路径（PDF、图表、数据、已有草稿、引用库）
- `output_contract` 的全部字段名（第 4 步 result.json 必须逐一回填，一个都不能漏）

### 第 1 步：读取材料、建立证据基

- 用 `pdf-text-tool` 提取每个 PDF 的原文，保留页/块定位；扫描页用 `ocr-tool`，图表用 `pdf-render-tool` 查看。
- 读取图表、数据、已有草稿、引用库。
- 在 `/app/work/evidence/` 下建立三个证据文件：

`claims.json`（事实与论断，每条都可定位）：

```json
{
  "claims": [
    {
      "claim_id": "C1",
      "text": "具体事实或论断的原文",
      "source_file": "materials/paper.pdf",
      "locator": "第3页 / Figure 2 / Table 1",
      "evidence_quote": "材料中支撑该论断的原文摘录",
      "confidence": "certain|partial|inferred"
    }
  ]
}
```

`citations.json`（引用元数据）：

```json
{
  "citations": [
    {
      "cite_key": "ref1",
      "authors": "作者（材料原文写法）",
      "year": "年份",
      "title": "标题（材料原文）",
      "venue": "期刊/会议/来源",
      "doi_or_url": "如有",
      "metadata_source": "该元数据来自材料的哪个位置"
    }
  ]
}
```

`gaps.json`（材料缺口、冲突、待人工确认项）：

```json
{
  "gaps": [
    {"id": "G1", "type": "missing|conflict|unverifiable", "description": "说明", "affected_claim": "C?"}
  ]
}
```

### 第 2 步：撰写四部分（先草稿后校对）

按 `task.md` 指定的体裁、受众、格式撰写，四部分齐全且彼此承接：

1. **研究背景**：从领域脉络、具体问题和技术约束入手，交代"为什么这个问题现在值得做"，落到具体未解决问题；禁止"近年来受到广泛关注"式空转铺垫。
2. **相关工作**：按方法路线/问题设定分组；对每组用同一组维度比较（问题设定、方法、数据与评价方式、适用条件、局限），准确转述每篇的结论、适用条件与局限，不逐篇摘要拼接。
3. **研究空白**：由已引文献的缺口推出（共同限制 / 未覆盖场景 / 相互冲突的结论），并写明本工作如何对应填补。
4. **贡献**：把方法、实验、结论压缩为可逐条核对的贡献条目，每条标注指向正文的证据位置。

写作时只用 `evidence/citations.json` 中已有的 `cite_key`；正文引用落在具体论断上，不随手新增引用。

### 第 3 步：逐条核验（写核分离的后半段）

用 `checklists/self_check.md` 逐项自查，重点：

- 每条论断是否在 `claims.json` 有来源；材料外事实是否已标注。
- 每条引用元数据是否与原文一致（作者、年份、来源、DOI）。
- 研究空白是否由已引文献的缺口推出，还是凭空断言。
- 每条贡献是否能在本工作的方法/图表/实验结果中找到对应证据。
- 引用覆盖是否含关键工作、代表性工作与近期进展。

把不一致与修改写入 `change_records`（见第 4 步）。

### 第 4 步：产出交付物（写入 /app/output/）

1. `manuscript.md` —— 可编辑主稿件（含四部分）；若契约要求 LaTeX/Office，再用 `latex-compiler` / `office-renderer` 生成对应格式。
2. `evidence/` —— 证据基副本（`claims.json`、`citations.json`、`gaps.json`）。
3. `change_records.md` —— 修改差异、每轮改动前后对照。
4. `uncertainty.md` —— 未确认项、材料缺口、异常与假设。
5. `result.json` —— 用 `scripts/build_result_json.py` 装配，或按下方 schema 手写。
6. 若交付物含 Office/幻灯片/图表，用 `office-renderer` 或 `latex-compiler` 生成**真实渲染的 PDF/PNG 预览**。

## result.json schema（必须包含，缺一不可）

```json
{
  "case_id": "<从契约读取>",
  "status": "success|partial|failed",
  "<output_contract 的每个字段>": "<逐一回填，字段名与契约完全一致>",
  "sources": "<事实/引用→来源映射，或指向 evidence/ 的路径说明>",
  "uncertainty": "<未确认项、材料缺口、冲突、假设>",
  "change_records": "<修改差异列表>"
}
```

若 `output_contract` 中定义了如 `target_artifact`、`fact_source_mapping`、`version_boundary` 等字段，用 `manuscript.md` 路径、`evidence/` 路径、`change_records.md` + `uncertainty.md` 内容分别回填；字段名以契约实际名称为准，不得自造别名或遗漏。

## 异常处理

| 情况 | 处置 |
|---|---|
| 材料不足 | 照常产出可写部分，缺口写入 `gaps.json` 与 `uncertainty.md`，`status=partial` |
| 引用库为空 | 不编造引用；仅使用材料中实际出现的文献；显式标注 |
| 引用查不到原文/元数据不全 | 标注元数据来源与置信度，缺项写 `null`，不猜 |
| 目标期刊/引用格式未知 | 用 `task.md` 指定默认；未指定则用数字序号引用并注明假设 |
| 语言未指定 | 保持材料原语言为主；需要时提供双语 |
| 空白缺乏依据 | 不硬造空白，标注"作者判断 / 待确认" |
| 工具缺失或失败 | 换替代方案（如 `pdftotext`），并在 `uncertainty` 记录 |
| 运行超时/预算不足 | 先写已完成的 `partial` 结果与 `status`，再补全 |

## 可用工具（运行时提供，按名调用）

`scientific-python`（脚本）、`pdf-text-tool`（PDF 文本+定位）、`pdf-render-tool`（页渲染）、`ocr-tool`（扫描件）、`latex-compiler`（LaTeX→PDF）、`office-renderer`（Office→PDF/PNG）、`browser-automation`（联网核验 DOI/元数据，需注明来源）、`font-discovery`（中文字体）。

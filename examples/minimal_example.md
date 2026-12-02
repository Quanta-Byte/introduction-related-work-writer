# 最小调用示例（全部为示意，非正式案例结果）

> 本文件是**示例**：输入与输出均为示意，用于说明接口与完整流程，不冒充任何正式案例结果。

## 输入

`/input/case.json`（示意）：

```json
{
  "case_id": "example-case-01",
  "task": "写引言",
  "audience": "领域期刊读者",
  "style": "正式学术",
  "language": "zh",
  "citation_style": "numeric",
  "materials": ["materials/main_paper.pdf", "materials/related.pdf"],
  "output_contract": {
    "target_artifact": "manuscript.md",
    "fact_source_mapping": "evidence/",
    "version_boundary": "change_records.md"
  }
}
```

`/input/task.md`（示意）：要求撰写"研究背景—相关工作—研究空白—贡献"四部分，引用落在具体论断上，保留来源与修改记录。

## 调用方式

1. 读 `/input/case.json` 与 `/input/task.md`，提取 `case_id`、约束与 `output_contract` 字段。
2. 用 `pdf-text-tool` 读取材料，建立 `evidence/claims.json`、`evidence/citations.json`、`evidence/gaps.json`。
3. 按四部分撰写 `/app/output/manuscript.md`，逐条核验后写 `change_records.md` 与 `uncertainty.md`。
4. 装配 `result.json`：

```bash
python scripts/build_result_json.py --case /input/case.json --out /app/output --status partial
```

## 示意输出（节选）

`/app/output/manuscript.md`（示意片段）：

> **研究背景** …在 X 场景中，现有方法受限于 Y 约束（[1]）…… **相关工作** 按 Z 技术路线分为三类：端到端、级联、检索增强；三者均未覆盖 W 场景（[2][3]）。**研究空白** 由 [2][3] 的共同限制推出…… **贡献** 本文提出 A，并在数据集 B 上验证，见 §4 图 2。

`/app/output/result.json`（示意）：

```json
{
  "case_id": "example-case-01",
  "status": "partial",
  "target_artifact": "manuscript.md",
  "fact_source_mapping": "evidence/",
  "version_boundary": "change_records.md",
  "sources": "evidence/",
  "uncertainty": "材料未给出超参数 w 的取值，已标注待人工确认。",
  "change_records": "v1→v2：修正 [3] 的结论转述与原文不一致处。"
}
```

# introduction-related-work-writer

引言与相关工作写作 Skill。围绕真实科研材料，产出可直接进入论文的「研究背景—相关工作—研究空白—贡献」四部分，并交付可逐条回溯的稿件、证据映射与修改记录。

## 用途与适用条件

- **用途**：从事实底稿/论文原文/图表/数据出发，完成引言的生成、改写、校对、补引用或结构化写作。
- **适用**：期刊、会议、学位论文、基金申请等正式学术写作；中/英/双语；数字序号或作者-年份引用格式。
- **不适用**：数值复现、仅摘要改写、脱离材料的自由写作、文献翻译。

## 核心方法

1. **写核分离**：先建证据基（`claims.json` / `citations.json` / `gaps.json`），再写正文，写完逐条核验。
2. **引用-论断绑定**：每条引用落在具体论断上，元数据与原文一致，缺项不猜。
3. **按路线分组**：相关工作按问题/方法/数据与评价方式分组，同维度比较取舍与局限。
4. **空白由缺口推出**：研究空白来自已引文献的共同限制、未覆盖场景或相互冲突结论。
5. **贡献对齐**：每条贡献对应正文方法/图表/实验证据，不夸大范围。

## 目录结构

```text
SKILL.md                      本体：用途、触发、规则、流程、输出 schema、异常处理
checklists/self_check.md      逐条核验清单
templates/evidence_table.md   事实与来源映射表模板
templates/related_work_matrix.md  相关工作分组比较矩阵模板
scripts/build_result_json.py  result.json 装配脚本（防御式，回填 output_contract）
examples/minimal_example.md   最小调用示例（示意输出已标注为示例）
README.md                     本文件
```

## 依赖与安装

- 无第三方 Python 依赖，`scripts/build_result_json.py` 仅用标准库，Python 3.8+ 即可。
- 运行时工具由平台镜像提供：`pdf-text-tool`、`pdf-render-tool`、`ocr-tool`、`latex-compiler`、`office-renderer`、`scientific-python`、`font-discovery`、`browser-automation`。

## 输入 / 输出

- 输入：`/input/case.json`、`/input/task.md`、材料文件（路径由契约给出）。
- 输出（`/app/output/`）：`manuscript.md`、`evidence/`、`change_records.md`、`uncertainty.md`、`result.json`，以及 Office/幻灯片/图表的真实渲染预览。

## 限制与维护

- 不新增材料外事实；材料不足、冲突、待人工确认项一律显式标注，不补造。
- 若契约含本 Skill 未覆盖的字段，按"未知字段保留为空、不编造"处理，并在 `uncertainty` 说明。
- 维护：修改分组维度或核验规则时，同步更新 `templates/` 与 `checklists/`，保持 SKILL.md 与说明一致。

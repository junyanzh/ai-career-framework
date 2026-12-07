---
schema_version: "1.0.0"
document_type: job_analysis
id: anl-replace-me
target_id: tgt-replace-me
interpreted_role: ""
interpretation_note: ""
requirements: []
unknowns: []
untrusted_content_notes: []
alignment_note: ""
next_action: ""
custom: {}
---

# 職缺分析怎麼填

每一條要求使用 `req-` 編號。

- `importance`：`must`、`preferred` 或 `unknown`。
- `gap_type`：`none` 要有 `evidence_ids`。`experience_gap` 表示你沒有這段經歷。`documentation_gap` 表示可能做過但工作區還沒寫。`unknown` 表示職缺沒說清楚。
- `interpretation_note` 寫你的解讀，不要寫成對方的原文，也不要寫成你的事實。

內文可以用表格複述，但以開頭的 YAML 為準。

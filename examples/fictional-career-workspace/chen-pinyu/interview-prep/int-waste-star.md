---
schema_version: "1.0.0"
document_type: interview_case
id: int-waste-star
title: 一間店的損耗
target_id: tgt-shanfeng
related_fact_ids:
  - prj-waste-bread
  - clm-waste-drop
framework: STAR
question: 請說一次你把損耗降下來的經驗。
intent: 看會不會說成全公司。
raw_answer: 我那間店下午常剩麵包。我改了平日的量，週損耗大概從 8% 到 5.5%。別的店我沒有改。
polished_answer: 2019 年我在自己當店長的那一間店，依四週報廢調整平日烘焙量。週損耗由約 8% 降到約 5.5%。這沒有推到其他門市。
feedback: 練習時一度說成全公司，已改回一間店。沒有因此新增事實。
promote_to_fact: false
verification:
  status: confirmed
  external_use: approved
  confidentiality: internal
  source: 與事實同一段確認
  source_type: user_statement
  verified_on: "2026-10-01"
custom: {}
---

# 損耗故事

範圍停在一間店。

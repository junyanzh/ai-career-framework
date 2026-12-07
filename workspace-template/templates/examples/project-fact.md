---
schema_version: "1.0.0"
document_type: project_fact
id: prj-example-shelf
title: 櫃位補貨週期調整
organization_id: emp-example-hean
organization_name: 河岸文具股份有限公司
period:
  start: "2024-03"
  end: "2024-06"
  precision: month
  label: 2024 年春季，自己那一間門市
business_context: 熱銷筆類常在週末前缺貨，週末後又剩下不暢銷的顏色。
problem: 補貨沿用全公司週期，沒有看這間門市的實際銷售。
personal_role: 門市主任。提出這間店的調整方式，沒有權限更改全公司制度。
responsibilities:
  - 統計四週的缺貨品項
  - 調整自己門市的叫貨日
actions:
  - 把暢銷筆類改成每週兩次叫貨，冷門色改成每兩週一次
methods_and_tools:
  - 門市銷售日報
decisions:
  - 先試三個品類，不一次改全部櫃位
collaborators:
  - 區輔導員同意試點，但沒有下令其他門市跟進
deliverables:
  - 一頁叫貨調整表，只在這間門市使用
status_note: 試點三個月後仍只在這間門市使用，沒有全公司採用。
owner_boundary: 周書宇負責這間門市的叫貨表。區輔導員保留否決權。
uncertainties:
  - 沒有做統計檢定
confidentiality_note: 不寫供應商合約價。
related_interview_ids: []
verification:
  status: confirmed
  external_use: approved
  confidentiality: internal
  source: 虛構範例
  source_type: user_statement
  verified_on: "2026-01-15"
claims:
  - id: clm-example-stockout
    text: 在自己負責的門市，熱銷筆類的週末缺貨次數約減少兩成，期間是 2024 年 3 月到 6 月。
    owner_boundary: 只含這一間門市的三個試點品類。
    must_not_extend: 不可寫成全公司缺貨下降，也不可寫成精確的 20.0%。
    verification:
      status: estimate
      external_use: approved
      confidentiality: internal
      source: 虛構範例，範圍由本人限定
      source_type: estimate_note
      verified_on: "2026-01-15"
superseded_claims: []
custom: {}
---

# 櫃位補貨週期調整

這是虛構範例的內文。重點是主張裡的「約」和「自己那一間門市」不能在履歷裡消失。

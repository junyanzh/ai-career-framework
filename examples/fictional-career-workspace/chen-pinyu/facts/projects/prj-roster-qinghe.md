---
schema_version: "1.0.0"
document_type: project_fact
id: prj-roster-qinghe
title: 四間門市的排班執行
organization_id: emp-qinghe
organization_name: 青禾生活百貨股份有限公司
period:
  start: "2023-01"
  end: "2023-06"
  precision: month
  label: 2023 年上半年
business_context: 四間門市的加班時數被區經理點名。
problem: 班表沒有反映平日與週末的實際來客。
personal_role: 區營運主任。負責執行與每週回報，不是制度的最終核定人。
responsibilities:
  - 收集四間店的加班原因
  - 依區經理核定的原則調整班表
actions:
  - 把固定雙人晚班改成平日可減一人、週末維持
methods_and_tools:
  - 門市出勤表
decisions:
  - 是否採用新原則由區經理核定
collaborators:
  - 人資提供出勤格式
  - 區經理核定
deliverables:
  - 每週異常回報
status_note: 四間店照這個原則執行到年底。沒有改成全公司政策。
owner_boundary: 陳品妤執行與回報。核定權在區經理。
uncertainties: []
confidentiality_note: 不寫同仁個人工時明細。
related_interview_ids:
  - int-roster-star
verification:
  status: confirmed
  external_use: approved
  confidentiality: internal
  source: 2026-08-05 本人確認
  source_type: user_statement
  verified_on: "2026-08-05"
claims:
  - id: clm-roster-hours
    text: 四間門市在執行期間，平均每人每月加班約減少 6 小時。
    owner_boundary: 原則由區經理核定，陳品妤負責班表與異常回報。
    must_not_extend: 不可寫成她制定全公司人事制度，也不可寫成精確的 6.0 小時。
    verification:
      status: estimate
      external_use: approved
      confidentiality: internal
      source: 2026-08-05 本人確認約數
      source_type: estimate_note
      verified_on: "2026-08-05"
superseded_claims: []
custom: {}
---

# 排班

履歷必須同時看得到「約減少 6 小時」和「核定在區經理」。

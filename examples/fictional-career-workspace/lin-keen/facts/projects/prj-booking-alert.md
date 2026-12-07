---
schema_version: "1.0.0"
document_type: project_fact
id: prj-booking-alert
title: 預約爽約預警
organization_id: emp-chengguang
organization_name: 澄光數位股份有限公司
period:
  start: "2023-02"
  end: "2023-08"
  precision: month
  label: 2023 年上半年，四家試點店
business_context: 使用澄光預約的商家抱怨客人未到，前台人力被空班占用。
problem: 既有系統只在前一天寄一封相同的信，沒有依過往未到紀錄調整。
personal_role: 產品工程師。負責資料整理、提醒規則與試點觀測，不是商家營運負責人。
responsibilities:
  - 整理預約與出席紀錄
  - 實作可調整的提醒規則
actions:
  - 用 SQL 核對四家試點店的預約與出席
  - 用 Python 產出每週例外清單，供客服主管決定是否加傳簡訊
methods_and_tools:
  - SQL
  - Python
decisions:
  - 先做規則提醒，不做需要額外個資的預測模型
collaborators:
  - 客服主管決定哪些店加入試點
  - 簡訊文案由客服撰寫
deliverables:
  - 試點店使用的提醒規則
  - 每週例外清單
status_note: 試點後規則仍在這四家店使用。沒有全客戶採用的證據。
owner_boundary: 林可恩負責規則與清單。是否對客人加傳簡訊由客服主管決定。
uncertainties:
  - 爽約率分母的精確定義尚未找回
confidentiality_note: 不寫試點商家的店名。
related_interview_ids:
  - int-booking-star
verification:
  status: confirmed
  external_use: approved
  confidentiality: internal
  source: 2026-03-08 虛構人物逐項確認
  source_type: user_statement
  verified_on: "2026-03-08"
claims:
  - id: clm-booking-noshow
    text: 四家試點店在觀察期間的爽約率由約 18% 降到約 11%。
    owner_boundary: 只含客服主管指定的四家店，不是全部客戶。
    must_not_extend: 不可寫成公司營收成長，也不可寫成精確到小數的百分比。
    verification:
      status: estimate
      external_use: approved
      confidentiality: internal
      source: 2026-03-08 本人依當時週報記憶確認為約數
      source_type: estimate_note
      verified_on: "2026-03-08"
  - id: clm-booking-rules
    text: 用 SQL 核對預約與出席，並用 Python 實作可調整的提醒規則與每週例外清單。
    owner_boundary: 規則與清單由林可恩實作。文案與是否加傳不是他的決定。
    must_not_extend: 不可寫成自建預測模型或資料科學平台。
    verification:
      status: confirmed
      external_use: approved
      confidentiality: internal
      source: 2026-03-08 本人確認
      source_type: user_statement
      verified_on: "2026-03-08"
superseded_claims: []
custom: {}
---

# 預約爽約預警

試點範圍是四家店。全客戶推廣沒有證據，履歷不能寫成產品已全面採用。

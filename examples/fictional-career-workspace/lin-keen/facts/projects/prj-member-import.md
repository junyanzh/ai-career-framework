---
schema_version: "1.0.0"
document_type: project_fact
id: prj-member-import
title: 會員資料對帳
organization_id: emp-chengguang
organization_name: 澄光數位股份有限公司
period:
  start: "2024-01"
  end: "2024-05"
  precision: month
  label: 2024 年第一季到五月
business_context: 商家從舊的會員表換到澄光時，同一人常有兩筆資料。
problem: 只靠姓名合併會把不同人併在一起。
personal_role: 產品工程師。提出對帳規則與例外清單。
responsibilities:
  - 列出不能自動合併的情況
  - 與客服確認例外怎麼人工處理
actions:
  - 寫下電話相同但姓名略有差異時要進例外清單的規則
methods_and_tools:
  - 試算表抽樣
  - 既有會員匯入流程
decisions:
  - 不做全自動合併
collaborators:
  - 同事把規則接上匯入程式並負責上線當日操作
deliverables:
  - 對帳規則說明
  - 例外清單格式
status_note: 已在匯入流程中使用。上線操作人不是林可恩。
owner_boundary: 規則由林可恩起草並經客服確認。上線執行與當日監控是同事。
uncertainties: []
confidentiality_note: 不貼商家的會員原始檔。
related_interview_ids: []
verification:
  status: confirmed
  external_use: approved
  confidentiality: internal
  source: 2026-03-09 本人確認分工
  source_type: user_statement
  verified_on: "2026-03-09"
claims:
  - id: clm-member-reconcile
    text: 起草會員重複資料的對帳規則與例外清單，並和客服確認哪些情況必須人工處理。
    owner_boundary: 不含上線當日的系統操作。
    must_not_extend: 不可寫成獨立完成會員系統上線，也不可寫成資料庫遷移專案負責人。
    verification:
      status: confirmed
      external_use: approved
      confidentiality: internal
      source: 2026-03-09 本人確認
      source_type: user_statement
      verified_on: "2026-03-09"
superseded_claims: []
custom: {}
---

# 會員資料對帳

這份事實用來說明協作邊界。履歷若需要這點，必須保留「規則」與「上線由同事執行」的差別。

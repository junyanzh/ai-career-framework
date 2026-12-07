---
schema_version: "1.0.0"
document_type: project_fact
id: prj-replace-me
title: ""
organization_id: null
organization_name: ""
period:
  start: null
  end: null
  precision: unknown
  label: ""
business_context: ""
problem: ""
personal_role: ""
responsibilities: []
actions: []
methods_and_tools: []
decisions: []
collaborators: []
deliverables: []
status_note: ""
owner_boundary: ""
uncertainties: []
confidentiality_note: ""
related_interview_ids: []
verification:
  status: unresolved
  external_use: undecided
  confidentiality: internal
  source: ""
  source_type: user_statement
  verified_on: null
claims: []
superseded_claims: []
custom: {}
---

# 專案事實怎麼填

識別碼和標題就足以先存檔。其餘等你記得再補。

內文建議使用這些標題，沒有內容就先不要編：

## 背景與目標

## 個人責任與分工

## 做過的事與取捨

## 交付與目前狀態

## 可主張與不可延伸

每一則對外用得到的句子，放到開頭 YAML 的 `claims`，並給 `clm-` 編號。被更正的舊句子放 `superseded_claims`，不要刪到無法追溯。

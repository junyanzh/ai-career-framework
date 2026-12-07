---
schema_version: "1.0.0"
document_type: project_fact
id: prj-pick-path
title: 揀貨路徑試點
organization_id: emp-nanwan
organization_name: 南灣物流科技有限公司
period:
  start: "2019-04"
  end: "2019-11"
  precision: month
  label: 2019 年，一個試點倉
business_context: 揀貨員在倉裡來回走路的時間被現場主管抱怨。
problem: 系統列出的揀貨順序沒有考慮這個倉的走道。
personal_role: 軟體工程師。和倉儲主管一起看一個倉的順序，沒有管理揀貨員。
responsibilities:
  - 調整該倉揀貨順序的排序規則
  - 協助比較試點前後的步行時間
actions:
  - 依倉儲主管提供的走道限制修改排序
methods_and_tools:
  - 倉儲系統既有的排序設定
decisions:
  - 只改一個倉，是否推廣由倉儲主管決定
collaborators:
  - 倉儲主管提供限制並決定不繼續推廣
deliverables:
  - 該倉使用的排序設定
status_note: 試點倉有採用。全倉推廣未完成，且不是林可恩的工作。
owner_boundary: 林可恩改的是排序設定。人員管理與推廣決定屬於倉儲主管。
uncertainties:
  - 沒有全倉的後續數字
confidentiality_note: 不寫倉庫地址。
related_interview_ids: []
verification:
  status: confirmed
  external_use: approved
  confidentiality: internal
  source: 2026-03-12 本人更正
  source_type: correction
  verified_on: "2026-03-12"
claims:
  - id: clm-pick-time
    text: 一個試點倉的平均揀貨步行時間約減少 12%。
    owner_boundary: 只限該試點倉，比較方式沿用現場原本的計時。
    must_not_extend: 不可寫成全公司效率提升，不可寫成帶領團隊。
    verification:
      status: estimate
      external_use: approved
      confidentiality: internal
      source: 2026-03-12 本人更正，數字來自當時試點紀錄的約數
      source_type: correction
      verified_on: "2026-03-12"
superseded_claims:
  - id: clm-pick-legacy-40
    text: 帶領 8 人團隊將揀貨效率提升 40%。
    owner_boundary: 這句來自舊履歷，本人否認。
    must_not_extend: 不得出現在任何對外履歷。
    verification:
      status: contradictory
      external_use: withheld
      confidentiality: internal
      source: 2024 年舊履歷；2026-03-12 本人更正
      source_type: legacy_resume
      notes: 已被 clm-pick-time 取代。
      verified_on: "2026-03-12"
custom: {}
---

# 揀貨路徑試點

2026-03-12 的更正優先於 2024 年舊履歷。新的履歷只能使用 `clm-pick-time`。

2026-11-28 使用者又口述一次「我做過揀貨路徑」。助理比對本檔後合併，沒有建立第二份專案。見工作紀錄。

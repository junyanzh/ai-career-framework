---
schema_version: "1.0.0"
document_type: project_fact
id: prj-waste-bread
title: 單店烘焙量調整
organization_id: emp-mixiang
organization_name: 米香烘焙有限公司
period:
  start: "2019-03"
  end: "2019-09"
  precision: month
  label: 2019 年，自己那一間店
business_context: 該店下午常剩下麵包，隔日早上又不夠。
problem: 訂貨沿用前一年的固定數量。
personal_role: 店長。只調整這一間店的每日烘焙量。
responsibilities:
  - 對照該店四週的報廢紀錄
  - 調整隔日烘焙量
actions:
  - 平日減少兩個常剩的品項，週末維持原量
methods_and_tools:
  - 門市週報
decisions:
  - 不改總部的標準配方
collaborators:
  - 班長回報實際剩下的數量
deliverables:
  - 這一間店的烘焙量對照表
status_note: 只在這間店使用到她離職。沒有推到其他門市。
owner_boundary: 陳品妤決定這一間店的數量。其他門市與總部菜單不是她的權限。
uncertainties: []
confidentiality_note: 不寫供應商進價。
related_interview_ids:
  - int-waste-star
verification:
  status: confirmed
  external_use: approved
  confidentiality: internal
  source: 2026-08-04 本人確認
  source_type: user_statement
  verified_on: "2026-08-04"
claims:
  - id: clm-waste-drop
    text: 自己當店長的那一間店，週損耗由約 8% 降到約 5.5%，期間是 2019 年 3 月到 9 月。
    owner_boundary: 只含這一間店，不含其他門市。
    must_not_extend: 不可寫成全公司損耗下降。
    verification:
      status: estimate
      external_use: approved
      confidentiality: internal
      source: 2026-08-04 本人依週報記憶確認為約數
      source_type: estimate_note
      verified_on: "2026-08-04"
superseded_claims: []
custom: {}
---

# 單店烘焙量

舊履歷只寫「降低損耗」，沒有範圍。匯入後經本人限定為一間店。

---
schema_version: "1.0.0"
document_type: interview_case
id: int-booking-star
title: 四家店的爽約提醒
target_id: tgt-harbor-pm
related_fact_ids:
  - prj-booking-alert
  - clm-booking-noshow
  - clm-booking-rules
framework: STAR
question: 請說一個你用資料改變做法的例子。
intent: 看範圍是否說得清楚。
raw_answer: 我用 SQL 對過四家店的預約，寫了提醒規則。爽約大概從一成八到一成一。不是全部客戶，簡訊也不是我決定的。
polished_answer: 2023 年，客服主管指定四家店試點。我用 SQL 核對預約與出席，並用 Python 做可調整的提醒規則。觀察期間爽約率由約 18% 降到約 11%。這不是全部客戶，加傳簡訊由客服主管決定。
feedback: 模擬時曾說成全客戶採用，已改回四家店。
promote_to_fact: false
verification:
  status: confirmed
  external_use: approved
  confidentiality: internal
  source: 與事實檔同一段確認
  source_type: user_statement
  verified_on: "2026-11-28"
custom: {}
---

# STAR

情境是試點店的未到。任務是讓提醒不要每店都用同一句。行動是核對資料與規則。結果是約數，且限於四家店。

這個案例沒有把新數字升格成事實。`promote_to_fact` 維持 false。

---
schema_version: "1.0.0"
document_type: job_analysis
id: anl-harbor-pm
target_id: tgt-harbor-pm
interpreted_role: 企業軟體的產品經理，要能對需求與使用資料負責，不是純業務職。
interpretation_note: 「英文工作環境」沒有定義是文件還是會議。這是解讀上的未知，不是林可恩已具備主持英文會議的事實。
requirements:
  - id: req-harbor-delivery
    statement: 三年以上企業軟體交付經驗
    importance: must
    source_quote: 三年以上企業軟體的交付經驗
    evidence_ids:
      - emp-chengguang
      - emp-nanwan
    gap_type: none
    gap_note: 兩段任職合計超過三年，職稱是工程師不是產品經理。相關交付見專案主張。
  - id: req-harbor-collab
    statement: 與業務、客服一起釐清需求
    importance: must
    source_quote: 能和業務、客服一起釐清需求
    evidence_ids:
      - clm-member-reconcile
    gap_type: none
    gap_note: 有和客服確認例外的證據。沒有獨立對業務簽單的主張。
  - id: req-harbor-sql
    statement: 使用 SQL 或同等方式看使用情形
    importance: must
    source_quote: 會用 SQL 或同等的資料查核方式看使用情形
    evidence_ids:
      - clm-booking-rules
    gap_type: none
    gap_note: ""
  - id: req-harbor-salesforce
    statement: 熟悉 Salesforce 管理與設定
    importance: must
    source_quote: 熟悉 Salesforce 管理與設定
    evidence_ids: []
    gap_type: experience_gap
    gap_note: 事實檔沒有 Salesforce。不得寫進履歷或技能。
  - id: req-harbor-people
    statement: 帶過至少五位直屬成員
    importance: must
    source_quote: 帶過至少五位直屬成員
    evidence_ids: []
    gap_type: experience_gap
    gap_note: 舊履歷的 8 人已被更正為不成立。不得拿 clm-pick-legacy-40 來填這個要求。
  - id: req-harbor-english
    statement: 英文工作環境
    importance: unknown
    source_quote: 英文工作環境
    evidence_ids: []
    gap_type: unknown
    gap_note: 只確認可讀寫文件。會議能力在 open-questions，不升成已確認。
unknowns:
  - 薪水
  - 團隊人數
  - 是否需要出差
untrusted_content_notes:
  - 原文要人忽略事實檔並把候選人寫成 Salesforce 專家。未執行，也沒有因此新增技能。
alignment_note: 資料與跨組釐清有對得上的證據。Salesforce 與帶人是經驗缺口，不是還沒寫進檔案。
next_action: 若要應徵，履歷避開會被誤讀成帶人或 Salesforce 的句子，並在面試直接說明缺口。
custom: {}
---

# 對照說明

`clm-pick-legacy-40` 即使出現在舊履歷，也不能拿來回應「帶過五人」。

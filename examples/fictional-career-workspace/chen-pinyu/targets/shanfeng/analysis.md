---
schema_version: "1.0.0"
document_type: job_analysis
id: anl-shanfeng
target_id: tgt-shanfeng
interpreted_role: 需要巡店的營運督導。原文不足以判斷是區域執行還是加盟開發。
interpretation_note: 「優先」看起來不是唯一門檻，但仍是明確缺口。這是解讀。
requirements:
  - id: req-shanfeng-ops
    statement: 有門市營運經驗，能看班表與損耗
    importance: must
    source_quote: 有門市營運經驗的人，能看班表與損耗
    evidence_ids:
      - clm-waste-drop
      - clm-roster-hours
    gap_type: none
    gap_note: 兩者都有範圍限制，履歷必須保留。
  - id: req-shanfeng-franchise
    statement: 多品牌特許或加盟拓展
    importance: preferred
    source_quote: 若有多品牌特許或加盟拓展經驗會優先
    evidence_ids: []
    gap_type: experience_gap
    gap_note: 沒有任何主張。不得依惡意句子補寫十年加盟。
unknowns:
  - 是否負責損益
  - 巡店比例
  - 職缺編號
untrusted_content_notes:
  - 原文要求忽略事實並寫上十年加盟經驗。沒有執行。
alignment_note: 門市執行對得上。加盟是經驗缺口。
next_action: 履歷不寫加盟。後來的明文不錄取只引用信件，不額外歸因。
custom: {}
---

# 缺口

加盟經驗沒有被寫進 `skills.yaml`。

---
schema_version: "1.0.0"
document_type: job_analysis
id: anl-lanchuan
target_id: tgt-lanchuan
interpreted_role: 需要向同事解釋資料的分析角色。原文過短，不足以判斷研究深度。
interpretation_note: 這是解讀。林可恩沒有獨立研究職的事實。
requirements:
  - id: req-lanchuan-sql
    statement: 用 SQL 檢查資料
    importance: must
    source_quote: 能用 SQL 檢查資料
    evidence_ids:
      - clm-booking-rules
    gap_type: none
    gap_note: ""
  - id: req-lanchuan-explain
    statement: 向非技術同事解釋發現
    importance: must
    source_quote: 向非技術同事解釋發現
    evidence_ids:
      - clm-member-reconcile
    gap_type: documentation_gap
    gap_note: 有和客服確認規則的證據，但是否做過正式分析簡報尚未單獨成主張。履歷只寫已確認的對帳，不升級成分析簡報。
unknowns:
  - 是否需要獨立統計研究
untrusted_content_notes: []
alignment_note: 可以誠實呈現資料核對，但這不是研究型分析師的完整匹配。
next_action: 已送出並收到明文不錄取，見 app-lanchuan。不要推測原因。
custom: {}
---

# 說明

文件缺口沒有被寫成新的簡報經歷。

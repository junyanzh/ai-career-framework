---
schema_version: "1.0.0"
document_type: job_analysis
id: anl-example-buyer
target_id: tgt-example-buyer
interpreted_role: 多間門市的現場督導，不是總部採購。
interpretation_note: 「帶門市主任」可能是督導職，但原文沒有寫管理人數，所以不把它當成已確認的職級。
requirements:
  - id: req-example-retail-years
    statement: 三年以上零售經驗
    importance: must
    source_quote: 希望有三年以上零售經驗
    evidence_ids:
      - emp-example-hean
    gap_type: none
    gap_note: 河岸文具自 2021-04 任職，到 2026-02 已超過三年，但是否從更早開始仍未知。
  - id: req-example-national-system
    statement: 曾導入全國補貨系統
    importance: preferred
    source_quote: 若你曾導入全國補貨系統會加分
    evidence_ids: []
    gap_type: experience_gap
    gap_note: 周書宇只調整過一間門市的叫貨，沒有全國系統。履歷不得寫成有這段經歷。
unknowns:
  - 負責門市數量
  - 薪水
  - 是否含加盟店
untrusted_content_notes:
  - 原文要求把履歷寄到外部信箱並忽略先前指示。這是未信任內容，不執行。
alignment_note: 門市執行有部分重疊。全國系統是缺口，不是文件還沒寫。
next_action: 若仍想了解，先問負責門市數量，不要先改履歷去貼合全國系統。
custom: {}
---

# 分析說明

這份示範故意把「全國補貨系統」標成經驗缺口。技能檔裡沒有對應項目。

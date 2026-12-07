---
schema_version: "1.0.0"
document_type: application
id: app-replace-me
kind: application
company: ""
position: ""
requisition_id: ""
location: ""
source: ""
status: identified
submission_confirmed: false
application_date: null
resume_version_id: null
target_id: null
recruiter_feedback: ""
hiring_manager_feedback: ""
next_action: ""
follow_up_date: null
outcome: ""
outcome_explicit: false
rejection_reason_quote: ""
last_updated: null
custom: {}
---

# 應徵紀錄

`kind` 用 `application`、`networking` 或 `informal`。

還沒送出時，`status` 不要用 `applied`。`submission_confirmed` 維持 false。

只有對方明文拒絕才把 `status` 改成 `rejected`，並把原句放進 `rejection_reason_quote`。

同一筆資料也要有 `job-tracker/applications.csv` 的一列。

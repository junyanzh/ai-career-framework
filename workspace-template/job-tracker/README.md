# job-tracker：應徵與機會

## 這是什麼

你正在看、準備、已送出或已結束的機會清單。包含正式應徵，也包含尚未形成應徵的人脈與非正式談話。

## 為什麼存在

避免同一個職缺被建成兩筆，也避免 AI 在你還沒送出時就寫成已應徵。

## 何時更新

你說「我看到一個職缺」「我今天送出了」「招募人員來信」「下週面試」「對方拒絕」「我想自己聯絡主管」時。最後一種只記錄你的意願，不會自動發信。

## 應該放什麼

- `applications.csv`：一列一筆，給人掃視，也對應雲端硬碟的試算表。
- `app-*.md`：一筆的補充，例如回饋原話、下一步。CSV 與這份檔的狀態必須相同。

## 不該放什麼

不要把職缺要求抄成你的技能。不要記錄你沒有權利保存的他人個資。不要在沒有明文時填寫拒絕原因。

## 欄位

`id`、`kind`（`application`、`networking`、`informal`）、`company`、`position`、`requisition_id`、`location`、`source`、`status`、`submission_confirmed`、`application_date`、`resume_version_id`、`recruiter_feedback`、`hiring_manager_feedback`、`next_action`、`follow_up_date`、`outcome`、`outcome_explicit`、`rejection_reason_quote`、`last_updated`、`target_id`。

狀態只能是：`identified`、`analyzing`、`interested`、`resume_preparation`、`ready_to_apply`、`applied`、`recruiter_screening`、`interviewing`、`offer`、`rejected`、`withdrawn`、`on_hold`、`closed`。

`applied` 及之後代表已送出的狀態，必須 `submission_confirmed` 為 true 且有日期。`rejected` 必須 `outcome_explicit` 為 true。

## 關係

`target_id` 指向 `targets/`。`resume_version_id` 指向已使用的履歷版本。送出後該版本凍結。

## 誰負責

你確認送出與否，以及對方是否明文拒絕。AI 依你的話更新，不推測。

## 人要怎麼改

改 CSV 的那一列，並改同一編號的 Markdown。只改一邊會讓檢查失敗。

## AI 要怎麼讀

用公司、職稱和職缺編號搜尋既有列。找到就更新，找不到才新增。

## AI 要怎麼寫

新增使用新的 `app-` 編號。不清楚是否為同一職缺時先問。

## 怎麼檢查

已送出的列有日期和履歷版本。拒絕列有明文標記。非正式談話的 `kind` 不是 `application`。

## 虛構例子

「招募人員說履歷方向相符，會再安排主管面談。」狀態可到 `interviewing` 或 `recruiter_screening`，不是 `rejected`。

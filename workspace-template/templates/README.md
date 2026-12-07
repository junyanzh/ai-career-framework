# templates：可再使用的空白格式

## 這是什麼

每一種工作區文件的空白格式，以及一份分開的虛構填寫範例。

## 為什麼存在

空白工作區的正式檔要保持空白。想看「填完長什麼樣」時看 `examples/`，不要把示範人物寫進 `facts/`。

## 何時使用

新增一筆資料前，複製對應的空白檔再改。也可以直接請 AI 照該檔的欄位新建。

## 檔案

| 空白格式 | 虛構填寫範例 |
| --- | --- |
| `profile.yaml` | `examples/profile.yaml` |
| `employment.yaml` | `examples/employment.yaml` |
| `skills.yaml` | `examples/skills.yaml` |
| `project-fact.md` | `examples/project-fact.md` |
| `job-description.md` | `examples/job-description.md` |
| `job-analysis.md` | `examples/job-analysis.md` |
| `positioning.md` | `examples/positioning.md` |
| `interview-case.md` | `examples/interview-case.md` |
| `interview-question.md` | `examples/interview-question.md` |
| `application.md` | `examples/application.md` |
| `resume-version.md` | `examples/resume-version.md` |
| `session-summary.md` | `examples/session-summary.md` |

示範人物是周書宇，任職於虛構的河岸文具。這些檔案只說明欄位，不是完整職涯，也不能被履歷引用。

## 不該放什麼

不要把你的真實資料存在這個資料夾。正式資料放在 `facts/`、`targets/`、`job-tracker/` 等位置。

## 誰負責

框架維護格式。你的工作區若改了欄位，優先放進 `custom`。

## 人要怎麼改

複製空白檔到正式位置，刪掉說明段，填入你的內容。

## AI 要怎麼讀寫

新建文件時對照空白檔的鍵。讀 `examples/` 只為了理解格式，不要把周書宇的句子寫進使用者的事實。

## 怎麼檢查

填寫範例應能通過結構描述。空白檔使用 `*-replace-me` 這類可辨識的編號，避免和真實編號混在一起。

## 虛構例子

周書宇把櫃位缺貨次數在自己負責的範圍內約減少兩成。這個「約」和範圍必須留在主張裡。

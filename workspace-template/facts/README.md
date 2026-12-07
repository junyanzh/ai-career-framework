# facts：職涯事實

## 這是什麼

工作區裡唯一可以支撐履歷句子的地方。

## 為什麼存在

把「發生過的事」和「這次履歷想怎麼講」分開。後者可以因職缺而不同，前者不行。

## 何時更新

匯入舊履歷、你補充一段經歷、你更正一句話、或面試中確認了以前沒寫下的事實時。

## 應該放什麼

| 檔案 | 內容 |
| --- | --- |
| `profile.yaml` | 怎麼稱呼你、所在地、語言、你願意放上履歷的聯絡方式、短述 |
| `employment.yaml` | 每段任職的組織、正式職稱、期間 |
| `skills.yaml` | 技能索引，以及支撐它的主張編號 |
| `education.yaml` | 學歷 |
| `certifications.yaml` | 證照。未核對是否仍有效時，不要寫成有效 |
| `open-questions.md` | 還沒有答案的問題 |
| `projects/` | 一個專案或一段可獨立說明的經歷一份檔 |

`profile.yaml` 的欄位：`display_name`、`headline`、`location`、`languages`、`contacts`、`summary`、`verification`、`custom`。聯絡方式的 `external_use` 決定它能不能出現在履歷上。

任職紀錄的欄位：`organization`、`organization_public_description`（給外部讀者的一句背景，不是你的功績）、`official_title`、`functional_title`（可省略；不可寫得比正式職稱更有權限）、`location`、`start`、`end`、`current`、`employment_type`、`summary`、`verification`。

技能的欄位：`name`、`category`、`evidence_ids`、`proficiency_note`、`verification`。不要用沒有定義的分數表示程度。

## 不該放什麼

不要把職缺要求抄進技能並標成已確認。不要把履歷草稿貼回來當事實。不要放密碼。

## 和其他部分的關係

`resumes/` 引用這裡的 `clm-` 編號。`interview-prep/` 可以寫得更長，但不能取代這裡。

## 誰負責

你確認狀態。AI 可以起草並標成 `imported_unverified` 或 `unresolved`。

## 人要怎麼改

打開 YAML。日期用 `2018-07` 這種年月，確認日用 `2026-03-12`。不確定就維持空陣列或 `unresolved`。

## AI 要怎麼讀

先讀本檔、`open-questions.md` 和 `projects/README.md`，再打開相關的幾份專案。不要用履歷反推事實。

## AI 要怎麼寫

新專案使用新的 `prj-` 編號。更正時保留舊主張。寫完更新專案索引和待確認清單。

## 怎麼檢查

每則準備寫進履歷的主張都有 `verification`。`confirmed` 必須有 `source` 和 `verified_on`。

## 虛構例子

見框架 `examples/fictional-career-workspace/`。空白範本不預填人物。

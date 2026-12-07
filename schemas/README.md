# 結構描述（schemas）

## 這是什麼

這個資料夾放工作區文件的機器可讀規則。程式用它檢查 YAML 的形狀，例如日期是不是 `2026-04-02`、識別碼有沒有重複種類的前綴。

## 為什麼存在

人讀的說明寫在 `docs/data-model.md` 和各資料夾的 README。機器讀的規則放在這裡，避免每個人對「狀態可以填什麼」有不同猜法。

## 何時更新

只有在框架要正式支援新欄位或新狀態時才改。改了就要提高可相容的方式：能加選填欄位就不要改掉舊欄位的意思。詳見 [遷移指南](../docs/migration-guide.md)。

## 應該放什麼

每一種工作區文件一份 JSON Schema。共用的識別碼和查核狀態放在 `common.schema.json`。

## 不該放什麼

不放任何人的真實職涯內容，也不放密碼或連線金鑰。

## 檔案與對應文件

| 結構描述 | 用在哪裡 |
| --- | --- |
| `common.schema.json` | 識別碼、查核狀態 |
| `workspace-config.schema.json` | `workspace-config.yaml` |
| `profile.schema.json` | `facts/profile.yaml` |
| `employment.schema.json` | `facts/employment.yaml` |
| `skills.schema.json` | `facts/skills.yaml` |
| `learning.schema.json` | `facts/education.yaml`、`facts/certifications.yaml` |
| `project-fact.schema.json` | `facts/projects/*.md` 開頭的 YAML |
| `target.schema.json` | `targets/*/meta.yaml` |
| `job-analysis.schema.json` | 職缺分析文件開頭的 YAML |
| `positioning.schema.json` | 定位文件開頭的 YAML |
| `application.schema.json` | `job-tracker/*.md` 開頭的 YAML |
| `resume-version.schema.json` | 履歷版本開頭的 YAML |
| `interview.schema.json` | 面試案例與題目開頭的 YAML |

## 誰負責

框架維護者。個人工作區不要各自改一份不相容的複本；個人要加的欄位放進各文件的 `custom`。

## 人要怎麼看

不必先學會 JSON Schema。每個欄位的中文意思寫在結構描述的 `description`，以及 `docs/data-model.md`。

## AI 要怎麼用

寫入工作區之前，照這份規則產生命名正確的欄位。不要為了通過檢查而捏造內容。缺資料就留空字串、空陣列或 `unresolved`。

## 怎麼檢查

在框架儲存庫執行：

```bash
python3 tools/verify_workspace.py workspace-template
```

## 虛構例子

識別碼 `prj-booking-alert` 合法。`Project 1` 不合法，因為有空白和大寫，而且沒有種類前綴。查核狀態 `confirmed` 合法。`已確認` 不合法，狀態值維持英文，畫面說明用中文。

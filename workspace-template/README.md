# 職涯工作區範本

作者：Zhuang Junyan（GitHub：`junyanzh`）。授權見 [LICENSE](LICENSE)。來源見 [SOURCE.md](SOURCE.md)。

## 這是什麼

這是一份空白工作區。初始化時把它放進你自己的私人 GitHub 儲存庫，或寫進你的雲端硬碟。不要把你的經歷填回公開的 `ai-career-framework`，也不要填回公開範本庫。

公開範本庫上線後，根目錄會與此目錄相同。框架更新範本不會自動覆蓋你已經在用的私人複本。

## 為什麼存在

讓每位使用者從同一套資料夾開始，AI 才知道事實、規則、職缺和履歷各放哪裡。

## 何時使用

第一次建立工作區時整份複製。之後只更新你自己工作區裡的檔案。框架升級時，對照 `docs/migration-guide.md`，不要整份覆蓋你已經寫入的事實。

## 應該放什麼

你的職涯資料。欄位可以先留空，之後再補。

## 不該放什麼

密碼、金鑰、你沒有權利交給外部服務的客戶原始資料。也不要放這個公開框架的測試與虛構人物全文；那些只是教材。

## 資料夾

| 資料夾 | 作用 |
| --- | --- |
| `facts/` | 事實，履歷只能引用這裡 |
| `guidelines/` | 你的寫作偏好 |
| `targets/` | 職缺原文、分析、定位 |
| `interview-prep/` | 面試故事與題目 |
| `job-tracker/` | 應徵與非正式談話 |
| `resumes/` | 各版本履歷 |
| `renderer/` | 把 Markdown 履歷轉成 HTML 的腳本 |
| `templates/` | 空白表格與一個虛構欄位示範 |
| `workspace-state/` | 給多個 AI 交接的短摘要 |
| `archive/` | 被取代的舊檔 |

## 誰負責

你負責確認事實。AI 負責依 `AGENTS.md` 整理、提問和草稿。已送出的履歷在你確認送出之後才凍結。

## 人要怎麼改

用任何文字編輯器打開 YAML 或 Markdown。不熟格式時，直接請 AI 改，並請它讀該資料夾的 README。雲端硬碟使用者改對應的文件即可。

## AI 要怎麼讀寫

先讀本檔和 `AGENTS.md`，再進入與任務相關的資料夾 README。

## 怎麼檢查

```bash
python3 tools/verify_workspace.py workspace-template
```

這行是在框架儲存庫裡檢查這份空白範本。你的私人工作區路徑會不同。

## 虛構例子

範本裡的檔案是空的。欄位長什麼樣子，看 `templates/examples/`。完整的虛構人物在框架的 `examples/`，不要複製進你的工作區。

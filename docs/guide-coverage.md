# 指南涵蓋對照

本表說明 `AI-CAREER-GUIDE.md` 如何對應既有文件。Coverage 只用這四種：Complete、Summarized、Reference only、Intentionally excluded。

沒有改資料模型，也沒有改 GitHub 或雲端硬碟轉接程式。

| Guide Section | Source Files | Coverage | Notes |
| --- | --- | --- | --- |
| 01 導論與心法 | `METHODOLOGY.md`、`README.md`、`docs/decisions.md` | Complete | 保留事實與產出分離、更正優先、職缺不是技能 |
| 02 最小可行架構 | `METHODOLOGY.md`、`prompts/adaptive-adoption.md` | Complete | 四類資訊；一份文件即可 |
| 03 完整參考架構 | `docs/architecture.md`、`workspace-template/` 各目錄 README | Summarized | 說明每部分的讀寫關係，不要求分成資料夾 |
| 04 職涯事實 | `docs/data-model.md`、`prompts/import-existing-resume.md`、`prompts/career-discovery.md`、`prompts/add-project-fact.md`、`prompts/update-career-fact.md` | Complete | 查核、對外、機密、出處四個維度都在；識別碼標成可選；新版履歷的四類比對 |
| 05 個人規則與定位 | `workspace-template/guidelines/`、`prompts/adaptive-adoption.md` | Summarized | 事實、偏好、策略分開；地區頁數不是硬規定 |
| 06 職缺分析 | `prompts/analyze-job-description.md`、`docs/data-model.md` | Complete | Match、Experience Gap、Documentation Gap、Unknown |
| 07 履歷寫作與審閱 | `workspace-template/guidelines/resume-writing.md`、`prompts/generate-targeted-resume.md`、`prompts/review-resume.md` | Complete | 含好壞對照；不把版面審閱說成一定做得到 |
| 08 面試準備 | `prompts/prepare-interview.md`、`prompts/record-interview-feedback.md`、`prompts/jd-gap-interview.md` | Complete | 潤稿不自動成為事實；補洞訪談同時產出事實與題目 |
| 09 應徵管理 | `prompts/track-application.md` | Complete | 未送出不是已應徵；沉默不是拒絕 |
| 10 AI 作業與交接 | `AGENTS.md`、`docs/ai-agent-guide.md`、`prompts/sync-workspace.md`、`prompts/export-and-migrate.md`、`prompts/offline-bootstrap.md`、`workspace-template/workspace-state/` | Summarized | 說明為什麼要留摘要與備份；不強制 revision 欄位；不能寫入時的交接包格式 |
| 11 隱私與安全 | `docs/privacy-and-security.md`、`examples/red-team/` | Complete | 未信任內容、最小權限、不代投 |
| 12 採用方式 | `START-HERE.md`、`prompts/adaptive-adoption.md`、`docs/quick-start-github.md`、`docs/quick-start-google-drive.md`、`docs/validation-report.md` | Complete | 能力描述分開：維護者實測與自動測試 |
| 13 虛構範例 | `examples/fictional-career-workspace/`、`examples/end-to-end-workflows/` | Summarized | 只用短劇情，不搬入完整事實庫 |
| 14 給 AI 的指令 | `prompts/bootstrap-prompt.txt`、`prompts/adaptive-adoption.md` | Summarized | 不要求先讀完整個儲存庫 |
| 15 來源與署名 | `CITATION.cff`、`LICENSE` | Complete | 作者 Zhuang Junyan |

## 刻意不放進指南的工程細節

| 內容 | Coverage | 原因 |
| --- | --- | --- |
| `schemas/` 的 JSON Schema 全文 | Intentionally excluded | 自由設計不必使用 |
| `tools/`、`tests/`、發布腳本 | Intentionally excluded | 維護者工具，不是使用者方法 |
| 識別碼前綴一覽 | Reference only | 完整範本才需要；指南只說可以不用 |
| Apps Script 與部署金鑰步驟 | Reference only | 指向儲存庫，不在指南裡重寫 |

## 來源之間的不一致

1. `METHODOLOGY.md` 寫成可以不讀其他網址；完整儲存庫仍用資料夾與 Schema 描述 GitHub 實作。建議維持兩層：心法與指南給自由採用，Schema 留給完整範本。不合併成單一實作，也不改資料模型。
2. 較早的 `docs/validation-report.md` 把雲端硬碟實機標成 Not tested，那是自動測試的範圍。維護者其後回報已在個人 Gmail 跑過腳本。建議兩種紀錄並存：自動測試仍是 Not tested；維護者實測另行列出。本輪沒有改轉接程式來「補上」那個測試。
3. `README.md` 曾把 1.1.2 寫成建議版本且尚未標籤。那是當時的發布狀態，不是方法衝突。目前 README 與本指南都是 1.2.0，標籤將由維護者在合併後建立。

上述項目都沒有改 Schema、轉接程式或既有工作區。

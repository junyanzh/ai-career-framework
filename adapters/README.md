# 儲存後端

兩邊存放同一套邏輯文件。1.0.0 沒有一支常駐程式同時登入 GitHub 和 Google。

| 操作 | GitHub | Google 雲端硬碟 |
| --- | --- | --- |
| `initialize_workspace` | 五條路徑見 `github/paths.md`。本機指令只複製資料夾，不建立遠端。範本 API 要等 `ai-career-workspace` 存在 | `google-drive/initialize.gs` 寫入完整範本並可續建。尚未在真實雲端硬碟執行 |
| `load_workspace_config` | 讀 `workspace-config.yaml` | 讀「工作區設定」文件開頭的欄位 |
| `list_documents` | 列目錄 | 列資料夾 |
| `read_document` | 讀檔 | 讀文件或試算表 |
| `create_document` | 新增檔，使用新識別碼 | 新增文件或一列 |
| `update_document` | 改檔並提交 | 改文件；重要版本另存 |
| `search_facts` | 搜尋 `facts/` | 先讀索引再打開文件 |
| `create_version_snapshot` | 新的 `resumes/.../vN/` | 複製文件並標凍結 |
| `update_application_record` | 改 CSV 與 Markdown | 改試算表與文件 |
| `record_change` | `session-log.md` 與 Git 提交 | 「變更紀錄」追加一段 |
| `verify_workspace` | `python3 tools/verify_workspace.py` | 1.0.0 沒有雲端端檢查程式。請把檔案還原成資料夾後再用同一支工具，或由助理依清單核對 |

已實作、可在本機執行的遷移格式是 `tools/export_bundle.py` 產生的 JSON。它不代替雲端硬碟的文件歷程。

新增後端時，請實作同一張表，並在 `docs/migration-guide.md` 寫下做不到的部分。

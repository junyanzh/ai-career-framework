# 工具

這些腳本給維護框架、或願意在自己電腦上檢查工作區的人。只請 AI 改檔的使用者不必安裝。

| 指令 | 作用 | 狀態 |
| --- | --- | --- |
| `python3 tools/verify_workspace.py <工作區>` | 檢查結構、結構描述、應徵狀態與履歷引用 | 已可使用 |
| `python3 workspace-template/renderer/render_resume.py <resume.md>` | 產生 HTML 與純文字 | 已可使用 |
| `python3 tools/export_bundle.py <工作區> <檔.json>` | 打包 | 已可使用 |
| `python3 tools/import_bundle.py <檔.json> <空資料夾>` | 還原並核對雜湊 | 已可使用 |
| `python3 tools/privacy_scan.py .` | 找非 example.com 信箱、手機與常見秘密格式 | 已可使用 |
| `python3 tools/build_template_export.py --out <目錄> --commit <sha>` | 產出可發布的範本目錄 | 已可在本機使用 |
| `python3 tools/drive_init_plan.py --check` | 確認雲端硬碟清單與範本一致 | 已可在本機使用 |
| `bash tools/publish_workspace_template.sh` | 用部署金鑰推送範本庫 | 沒有金鑰會停止。尚未對真實範本庫執行 |

安裝檢查所需套件：

```bash
python3 -m pip install -r requirements-dev.txt
```

`verify_workspace.py` 的 `--profile example` 會另外要求專案索引列出每一份專案。空白範本用預設的 `starter`。

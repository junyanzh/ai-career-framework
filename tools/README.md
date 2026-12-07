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

需要 Python 3.9 或更新。請在虛擬環境安裝，並先升級 pip。舊的 pip 可能裝不了套件：

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

`requirements-dev.txt` 釘選 PyYAML 6.0.1 與 jsonschema 4.17.3，避免需要很新的 pip。檢查程式若遇到較新的 jsonschema 也能用。Windows 的啟動指令是 `.venv\Scripts\activate`。

`verify_workspace.py` 的 `--profile example` 會另外要求專案索引列出每一份專案。空白範本用預設的 `starter`。

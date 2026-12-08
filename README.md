# AI Career Framework

以證據管理職涯，而不是每次求職都重寫一份靜態履歷。

作者：[Zhuang Junyan](https://github.com/junyanzh)（GitHub：`junyanzh`）  
授權：MIT  
版本：1.2.0（標籤將由維護者在合併後建立）

第一次使用請先看 [START-HERE.md](START-HERE.md)。想理解方法，可讀 [完整指南](AI-CAREER-GUIDE.md) 或較短的 [核心心法](METHODOLOGY.md)。

想讓聊天 AI 讀方法、而不必讀整個儲存庫：公開頁已於 2026-12-08 部署，可公開讀取，網址是 https://junyanzh.github.io/ai-career-framework/ 。離線純文字是 [docs/ai-career-guide.txt](docs/ai-career-guide.txt)。想用完整框架，仍使用本儲存庫。已經有私人工作區就繼續用，不要重建。

本專案是一套 AI 職涯知識管理方法，GitHub 與 Google 雲端硬碟是兩種完整參考實作，不是採用這套方法的必要條件。你也可以讓自己的 AI 參考分類後設計適合你的架構。

這個框架把職涯資料分成事實、寫作規則、目標職缺、面試筆記和履歷版本。履歷是從已確認的事實選出來的。舊履歷上的句子不會自動變成事實。職缺上的要求也不會自動變成你的技能。

說明使用繁體中文。檔案名稱和欄位鍵維持英文，方便工具處理。

## 適合誰

- 想讓 AI 幫忙準備求職，但不希望它編造經歷的人。
- 使用 GitHub，希望有變更歷史的人。
- 只使用 Google 雲端硬碟、不寫指令的人。
- 工程、顧問、業務、行銷、財務、營運、產品、研究等不同工作都適用。例子裡有一位產品工程師，也有一位門市營運主管。

## 它和履歷產生器的差別

履歷產生器通常吃進職缺，吐出一份好看的文字。這個框架先保存可追溯的事實，再針對職缺挑選證據。沒有證據的要求會被標成缺口。已送出的版本會凍結，不在原檔上默默改寫。

## 快速開始

先選擇想採用的方式，再決定私人資料放在哪裡。已有工作區就沿用，不必重建。不要把個人經歷放進這個公開儲存庫，也不要 Fork 它來存放個人資料。

| 你的情況 | 去哪裡 |
| --- | --- |
| 第一次使用 | [START-HERE.md](START-HERE.md) |
| 已經有工作區 | 把網址和同一段提示詞交給 AI，不要重建 |
| A：完整 GitHub 範本 | 直接打開 https://github.com/junyanzh/ai-career-workspace/generate ，說明見 [docs/quick-start-github.md](docs/quick-start-github.md) |
| B：完整 Google 雲端硬碟範本 | [docs/quick-start-google-drive.md](docs/quick-start-google-drive.md) |
| C：自由設計（建議初次嘗試者考慮） | [核心心法](METHODOLOGY.md) 與 [自由採用指引](prompts/adaptive-adoption.md)，可以沿用現有文件或任何合適的私人工具 |
| 你是 AI 助理 | [prompts/initialize-workspace.md](prompts/initialize-workspace.md) 與 [AGENTS.md](AGENTS.md) |

想只把方法交給 AI、而不必讀整個儲存庫，用這段。公開頁已於 2026-12-08 可讀。若這個 AI 讀不到網頁，改提供 [docs/ai-career-guide.txt](docs/ai-career-guide.txt)。

```text
請閱讀以下 AI Career Framework 指南：
https://junyanzh.github.io/ai-career-framework/
理解其職涯知識管理方法、資訊分類、元件關係、履歷寫作原則及 AI 協作方式。
你不需要 Clone、Fork 或閱讀整個 GitHub Repository。
請根據我的職涯背景、現有工具、使用習慣及你實際具備的能力，協助我選擇完整 GitHub 範本、完整 Google Drive 範本，或自行設計適合我的架構。
如果你無法完整讀取頁面，請告訴我，我會提供離線指南文件。
```

若要沿用完整範本的檢查步驟，把這段貼給你的 AI 助理：

```text
請參考 https://github.com/junyanzh/ai-career-framework 的職涯知識管理心法，先了解我是否已有工作區，並讓我選擇 A：完整 GitHub 範本、B：完整 Google 雲端硬碟範本、C：自由設計（可沿用現有工具）。不確定時先推薦最簡單的方式，不要強制複製架構。只有選 A 才向 GitHub API 確認範本存在、is_template 為真、檔案齊全，再用 https://github.com/junyanzh/ai-career-workspace/generate 或適合的初始化路徑。確認私人權限之前不要寫入個人經歷；不要 Fork，不要覆蓋已有檔案。若讀不到框架，請依事實、個人規則、職涯機會、產出四類資訊分開管理，不虛構經歷，保留重要版本，並讓我選擇自己的方式。
```

較長的同一套步驟在 [prompts/bootstrap-prompt.txt](prompts/bootstrap-prompt.txt)，與上面這段不衝突。

AI 能否讀取這個儲存庫取決於實際工具與權限。例如 Gemini 或 Perplexity 若讀不到，請直接貼上 [核心心法](METHODOLOGY.md) 或 [離線貼上說明](prompts/offline-bootstrap.md) 全文；不需要先連接 GitHub。只能讀、不能寫入私人空間的 AI，由你自己保存產出並在下次提供。

匯入舊履歷之前，先拿掉客戶名稱與內部數字。私人儲存庫不代表雇主允許你把這些內容交給外部 AI。詳見 [隱私與安全](docs/privacy-and-security.md)。

## 日常可以請 AI 做的事

| 你想做的事 | 提示詞 |
| --- | --- |
| 匯入舊履歷，或比對新版履歷 | [prompts/import-existing-resume.md](prompts/import-existing-resume.md) |
| 從零回想經歷 | [prompts/career-discovery.md](prompts/career-discovery.md) |
| 新增一段專案 | [prompts/add-project-fact.md](prompts/add-project-fact.md) |
| 更正已寫下的事實 | [prompts/update-career-fact.md](prompts/update-career-fact.md) |
| 分析一份職缺 | [prompts/analyze-job-description.md](prompts/analyze-job-description.md) |
| 用職缺補經歷、同時收集面試題 | [prompts/jd-gap-interview.md](prompts/jd-gap-interview.md) |
| 產生針對職缺的履歷 | [prompts/generate-targeted-resume.md](prompts/generate-targeted-resume.md) |
| 檢查履歷是否越界 | [prompts/review-resume.md](prompts/review-resume.md) |
| 更新應徵進度 | [prompts/track-application.md](prompts/track-application.md) |
| 準備面試 | [prompts/prepare-interview.md](prompts/prepare-interview.md) |
| 記下面試回饋 | [prompts/record-interview-feedback.md](prompts/record-interview-feedback.md) |
| 讓另一個 AI 接手 | [prompts/sync-workspace.md](prompts/sync-workspace.md) |
| 換儲存位置 | [prompts/export-and-migrate.md](prompts/export-and-migrate.md) |

每個檔案裡都有一段可以直接複製的提示詞，也寫了 GitHub 和雲端硬碟各自怎麼改檔。自由設計的使用者可參考操作原則，不必沿用檔名、欄位或工具。

## 資料怎麼流動

```mermaid
flowchart LR
  facts[事實]
  rules[寫作規則]
  job[職缺與定位]
  resume[履歷版本]
  facts --> resume
  rules --> resume
  job --> resume
```

事實優先於履歷。最新的本人更正優先於舊履歷。細節見 [資料模型](docs/data-model.md) 和 [架構](docs/architecture.md)。

## 儲存庫地圖

| 路徑 | 用途 |
| --- | --- |
| [docs/](docs/getting-started.md) | 使用說明、架構、隱私、遷移 |
| [prompts/](prompts/initialize-workspace.md) | 給 AI 的作業提示詞 |
| [workspace-template/](workspace-template/README.md) | 複製到個人私人工作區的空白範本 |
| [examples/](examples/fictional-career-workspace/README.md) | 虛構人物的完整示範 |
| [adapters/](adapters/README.md) | GitHub 與雲端硬碟的操作對照 |
| [schemas/](schemas/README.md) | 機器可讀的欄位規則 |
| [tools/](tools/README.md) | 檢查、打包、履歷轉檔的進入點 |

## 已能使用的功能，以及只有說明的部分

已附在這個儲存庫、可以在本機執行：

- 空白工作區範本與欄位規則。
- `adapters/github/init-workspace.sh`：在你的電腦產生工作區資料夾，並把私人設定留成尚未確認。它不會上傳，也不會建立 GitHub 儲存庫。
- `adapters/google-drive/initialize.gs`：寫了完整文件、試算表、略過已存在檔案，以及私人檢查。作者沒有在真實雲端硬碟執行過。
- `tools/build_template_export.py`：把 `workspace-template/` 收成可發布的目錄，不含虛構人物工作區。
- `tools/publish_workspace_template.sh`：在部署金鑰存在時才會推送到範本庫。沒有金鑰會停止。這次沒有對真實範本庫推送過。
- `workspace-template/renderer/render_resume.py`：把履歷 Markdown 轉成 HTML 與純文字。
- `tools/verify_workspace.py`：檢查結構、引用和已凍結版本的雜湊。
- `tools/export_bundle.py` 與 `tools/import_bundle.py`：把工作區打成一份 JSON 再還原。

由人或 AI 依文件操作、沒有另外一支代你登入的服務：

- 在 GitHub 網站建立私人儲存庫。
- 由具備權限的助理讀寫雲端硬碟文件與試算表。
- 用瀏覽器把 HTML 列印成 PDF。

尚未實作，不能當成現成功能：在這個測試裡實際呼叫範本 API 建庫、在真實雲端硬碟跑完初始化、DOCX、LaTeX、自動雙向同步、代送應徵、職缺網站整合。

範本庫 https://github.com/junyanzh/ai-career-workspace 已公開且為 Template。它的內容對應某次框架提交；框架再改範本之後，要等發布流程跑完才會一致。

作者要建立範本庫與部署金鑰的步驟見 [docs/owner-setup.md](docs/owner-setup.md)。

## 這個框架不做的事

- 不要求兩頁履歷。頁數寫在你的偏好裡。
- 不代替你向雇主送出資料或發信。
- 不保證私人資料夾就等於雇主允許你把內部文件交給外部 AI。見 [隱私與安全](docs/privacy-and-security.md)。
- 不把虛構例子裡的公司當成真實職缺。

## 檢查

需要 Python 3.9 或更新。只使用工作區、請 AI 改檔的人不必安裝套件。

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests
python tools/verify_workspace.py workspace-template
```

Windows 請把 `source .venv/bin/activate` 換成 `.venv\Scripts\activate`。若 `pip install` 失敗，先確認已經執行過上一行的 `pip install --upgrade pip`。


## 參與與引用

參與方式見 [CONTRIBUTING.md](CONTRIBUTING.md)。引用見 [CITATION.cff](CITATION.cff)。安全回報見 [SECURITY.md](SECURITY.md)。

## 已知限制

見 [驗證報告](docs/validation-report.md)。架構取捨見 [決定紀錄](docs/decisions.md)。

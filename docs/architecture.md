# 架構

這份說明給想知道「資料放哪、誰可以改、GitHub 和雲端硬碟如何對得起來」的人。第一次使用請先看 [開始使用](getting-started.md)。

## 三層不要混在一起

| 層 | 是什麼 | 放哪裡 |
| --- | --- | --- |
| 公開框架 | 說明、提示詞、檢查工具、虛構例子、範本的維護來源 | `junyanzh/ai-career-framework` 的 `workspace-template/` |
| 公開範本庫 | 只有空白工作區，已設成 GitHub Template | [junyanzh/ai-career-workspace](https://github.com/junyanzh/ai-career-workspace)。內容由發布流程從 `workspace-template/` 推出，不會自動改使用者的私人複本 |
| 私人工作區 | 某個人的事實、職缺、履歷、應徵 | 使用者自己的私人 GitHub 儲存庫或雲端硬碟 |
| 產生結果 | 針對某個職缺寫出的履歷 | 工作區裡的 `resumes/`，它不是事實來源 |

```mermaid
flowchart TB
  subgraph framework [公開框架]
    docs[說明與提示詞]
    template[workspace-template]
    tools[檢查與 HTML 工具]
  end
  subgraph workspace [私人工作區]
    facts[facts 事實]
    rules[guidelines 規則]
    targets[targets 職缺]
    interview[interview-prep 面試]
    tracker[job-tracker 追蹤]
    resumes[resumes 履歷版本]
    state[workspace-state 協作摘要]
  end
  template -->|初始化時複製，不自動回寫使用者的私人庫| workspace
  facts --> resumes
  rules --> resumes
  targets --> resumes
  facts --> interview
  targets --> tracker
  resumes --> tracker
  state -.->|只放索引與決定，不複製全文| facts
```

## 工作區裡誰說了算

事實檔是唯一可以支撐對外句子的來源。規則檔決定怎麼寫，不增加新事實。職缺檔記錄別人要求什麼。履歷檔是依前三項選出來的說法。面試檔可以比履歷更完整，但潤飾過的故事不能自動升級成已確認事實。

協作狀態檔只寫「現在在忙什麼、決定了什麼、下一步是什麼」，並連到正式檔案。不要把整個職涯再抄一份進去。

## 邏輯操作

下面這些操作兩邊都要做得到。1.0.0 在 GitHub 形式下可由人或 AI 直接改檔，並可用 `tools/verify_workspace.py` 檢查。雲端硬碟由具備該雲端硬碟權限的 AI，依 [操作對照](../adapters/README.md) 建立對應的文件與試算表。

| 操作 | 意思 | GitHub | Google 雲端硬碟 |
| --- | --- | --- | --- |
| `initialize_workspace` | 建立空的工作區結構 | `adapters/github/init-workspace.sh`，再建立私人儲存庫 | `adapters/google-drive/initialize.gs` 建立資料夾骨架；內文由 AI 依範本寫入 |
| `load_workspace_config` | 讀取後端、語言、篇幅偏好 | 讀 `workspace-config.yaml` | 讀「工作區設定」文件開頭的欄位表 |
| `list_documents` | 列出某一類文件 | 列出資料夾 | 列出資料夾內的檔案編號 |
| `read_document` | 讀一份文件 | 讀檔 | 讀文件或試算表範圍 |
| `create_document` | 新增 | 新增檔案，沿用不重複的識別碼 | 新增文件或列，寫入同一個識別碼 |
| `update_document` | 更新 | 修改檔案並留下提交紀錄 | 修改文件；重要版本另存快照 |
| `search_facts` | 找相關事實 | 搜尋 `facts/`，再讀中選的檔 | 先讀專案索引，再打開對應文件 |
| `create_version_snapshot` | 凍結一份產出 | 新的 `resumes/<目標>/vN/`，已送出則寫入雜湊 | 複製文件並在索引註明凍結 |
| `update_application_record` | 更新應徵 | 改 CSV 與同識別碼的 Markdown | 改試算表列與說明文件 |
| `record_change` | 記下決定 | `workspace-state/session-log.md`，以及 Git 提交 | `變更紀錄` 文件追加一段 |
| `verify_workspace` | 檢查結構與引用 | `python3 tools/verify_workspace.py <工作區>` | 依同一份清單人工或由 AI 核對索引；1.0.0 沒有雲端硬碟專用檢查程式 |

儲存後端的差異與限制寫在 [遷移指南](migration-guide.md)。

## 一個職缺怎麼流過系統

```mermaid
sequenceDiagram
  participant 人
  participant 事實 as facts
  participant 職缺 as targets
  participant 履歷 as resumes
  participant 追蹤 as job-tracker
  人->>職缺: 貼上職缺原文
  職缺->>事實: 只讀已確認的證據
  事實-->>職缺: 對得上的主張，或明確的缺口
  人->>履歷: 同意後才產出新版本
  人->>追蹤: 真的送出後才標成已應徵
```

職缺裡出現的技能，若事實檔沒有證據，分析結果標成缺口，不寫進履歷。

## 延伸點

不改核心檔也能加的東西：

- `guidelines/` 裡的職業補充。
- 提示詞目錄中的新流程，只要它讀寫既有文件。
- `custom` 欄位。
- 新的儲存後端：實作同一張邏輯操作表，並在遷移指南補上對照。
- 新的渲染方式：放在工作區 `renderer/`，且在該目錄 README 標明是已實作、可選或計畫中。

## 版本

框架版與工作區結構版目前都是 `1.0.0`，寫在工作區的 `workspace-config.yaml`。結構升級步驟見遷移指南。

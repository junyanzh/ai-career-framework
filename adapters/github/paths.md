# GitHub 初始化的五條路徑

個人工作區必須是使用者自己帳號下的私人儲存庫。不要 Fork `ai-career-framework` 或 `ai-career-workspace`。Fork 預設是公開的。

`junyanzh/ai-career-workspace` 是公開範本庫。使用路徑 A、B、C 之前，先查 GitHub API，不要靠舊文件假設它不存在。檢查項目是：儲存庫存在、`is_template` 為 true、不是私人庫、目錄包含框架 `workspace-template` 的檔案、`TEMPLATE_COMMIT.txt` 是 40 字元的提交編號。工具是 `python3 tools/check_template_repo.py --live`。任一項失敗才改走路徑 D 或 E，並寫明失敗原因。

設定檔裡的 `visibility` 不能代替平台上的 Private 標示。`visibility_check.method` 在確認前必須維持 `not_checked`。確認時記下方法、日期、擁有者，以及你實際看到的證據，再把 `platform_private` 設成 true。沒看到就不要設。

## 路徑 A：範本 API

助理已有使用者的 GitHub 連線，而且範本庫已存在時：

```http
POST /repos/junyanzh/ai-career-workspace/generate
```

```json
{"owner":"<使用者帳號>","name":"my-career-workspace","private":true,"include_all_branches":false}
```

不需要 clone。建立後用 API 讀取該儲存庫，確認 `owner.login` 是使用者指定的帳號，且 `private` 是 true。然後寫入唯一的 `workspace_id`、`backend: github`、`created_on`、`provenance`，並在 `visibility_check` 記下 `method: github_api`。

這條 API 沒有在這個框架的測試裡被呼叫過。

## 路徑 B：網頁（GitHub 使用者的直接入口）

檢查通過後，請使用者打開：

https://github.com/junyanzh/ai-career-workspace/generate

選自己的帳號、輸入名稱、選 Private、建立，然後把新網址交回來。使用者不必逐一複製檔案。助理接手後做與路徑 A 相同的確認和設定，方法記 `github_web`。

若 API 檢查失敗，不要把這個網址說成已經建立成功。

## 路徑 C：GitHub CLI

只有使用者本來就有 `gh` 登入時才用：

```bash
gh repo create my-career-workspace --private --template junyanzh/ai-career-workspace
```

不要為了初始化而加上 `--clone`。需要本機檔案時才另外 clone。建立後一樣要確認擁有者與 private。

這條指令沒有在測試裡對 GitHub 執行過。

## 路徑 D：只有連線、沒有終端機

1. 請使用者在 https://github.com/new 建立私人儲存庫。可以先有一個 README。不要選 Fork。
2. 使用者把網址給助理。
3. 助理用 API 或連線讀取公開框架的 `workspace-template/`，把檔案寫進使用者的儲存庫。檔案清單與範本目錄一致，可用 `python3 tools/build_template_export.py` 在有本機時核對；沒有本機就依該目錄逐一寫入。
4. 不要寫入 `examples/`、`tests/`、`tools/`。
5. 確認擁有者與 private 之後才改 `visibility_check`。

寫入 API 本身沒有在測試裡對 GitHub 呼叫過。清單與範本一致這件事有本機測試。

## 路徑 E：本機複製（備用）

```bash
bash adapters/github/init-workspace.sh ~/my-career-workspace
```

這支指令只在電腦上產生資料夾，並把 `visibility_check` 留在 `not_checked`。它不會建立遠端，也不會上傳。之後若要上傳，目標必須是使用者自己的新私人儲存庫，不是這個公開框架。

這支指令有本機測試。

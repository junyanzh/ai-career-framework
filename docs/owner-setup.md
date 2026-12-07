# 作者要親手做的設定

這些事無法由這份程式代做。請在 GitHub 網頁完成。不要把權杖或私鑰貼到對話、議題或提交紀錄。

框架儲存庫不要設成 Template。從它產生的複本會連測試和虛構人物一起複製出去。只有工作區範本庫可以當 Template。

以下第 1 到第 3 步已經完成：公開庫 `junyanzh/ai-career-workspace` 存在、Template 已勾選、部署金鑰與 `WORKSPACE_TEMPLATE_DEPLOY_KEY` 已設定，而且發布流程成功跑過一次。

這份框架若再改 `workspace-template/`，合併到 `main` 之後請再手動執行一次 `publish-workspace-template`。不要在合併前跑，否則會發布尚未合併的內容。標籤仍請你自己決定。1.1.1 已發布。這次建議在確認範本庫內容後打 `v1.1.2`。

## 1. 建立公開範本庫（已完成，留作紀錄）

1. 打開 https://github.com/new
2. 擁有者選 `junyanzh`，名稱填 `ai-career-workspace`
3. 選 Public。這個庫只放空白範本，不放個人經歷。
4. 不要勾選加入 README、.gitignore 或授權，讓它是空的。
5. 建立儲存庫。

## 2. 把範本庫設成 Template

在 `junyanzh/ai-career-workspace` 的 Settings → General，勾選 Template repository。

## 3. 做一隻只能寫入範本庫的部署金鑰

在你自己的電腦：

```bash
ssh-keygen -t ed25519 -f workspace-template-deploy -C "ai-career-workspace-publish" -N ""
```

- 公開鍵 `workspace-template-deploy.pub`：加到 `ai-career-workspace` 的 Settings → Deploy keys，並勾選 Allow write access。不要加到框架庫，也不要加到其他庫。
- 私鑰 `workspace-template-deploy`：加到 `ai-career-framework` 的 Settings → Secrets and variables → Actions，名稱必須是 `WORKSPACE_TEMPLATE_DEPLOY_KEY`。用網頁貼上後，刪掉本機私鑰或收好。不要貼到聊天。

## 4. 發布一次

把本變更合併到 `main` 之後，到框架庫的 Actions，選 `publish-workspace-template`，在 `main` 上手動執行。

成功時，`ai-career-workspace` 會出現 `AGENTS.md`、`LICENSE` 和 `workspace-template` 的目錄，且沒有 `examples/`。失敗時工作流程會停下來，不會假裝已經同步。

這條發布路徑在寫下這份說明時還沒有對真實範本庫跑過，因為庫還不存在。

## 5. 標籤

建議在你確認範本庫內容正確之後，再於框架庫的 `main` 打 `v1.1.0`。這次變更沒有代為打標籤。

## 不要做的事

- 不要把 `ai-career-framework` 設成 Template repository。
- 不要把個人履歷推進範本庫。
- 不要把部署金鑰設成能寫入你的私人履歷庫。

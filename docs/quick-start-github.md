# GitHub 快速開始

你的職涯儲存庫必須在你自己的帳號下，而且是 Private。你不需要先學會 Git。

直接入口：

https://github.com/junyanzh/ai-career-workspace/generate

選你的帳號、輸入名稱、選 Private、建立，然後把新網址交給 AI。不要 Fork。

AI 在帶你走這一步之前，應先向 GitHub 確認範本庫存在、已設成 Template、檔案齊全。檢查失敗才改用 [其他路徑](../adapters/github/paths.md)，並告訴你哪一項失敗。

## 你自己按網頁

1. 打開上面的 generate 網址。
2. 擁有者選你自己，名稱可用 `my-career-workspace`，選 Private。
3. 建立後把網址給助理。
4. 請它確認頁面上是 Private、擁有者是你，再寫入 `workspace_id` 與 `visibility_check`。
5. 兩件都對了，才把舊履歷給它。

## 助理沒有辦法開網頁時

它若已有你的 GitHub 連線，可以用範本 API，`private` 必須為 true。只有連線、沒有終端機時，請你先建一個空白私人庫，它再寫入檔案。本機指令 `adapters/github/init-workspace.sh` 只是備用，不會建立遠端，也不會把私人設成已確認。

## 完成的樣子

你有一個自己的私人儲存庫網址。裡面有 `facts/`、`guidelines/`、`AGENTS.md`、`workspace-config.yaml`。`AGENTS.md` 指向框架的提示詞索引，換一個對話也能繼續。你親眼看過頁面上的 Private。

## 停住時

- 助理要你貼權杖：拒絕。
- 儲存庫是公開的：先改回 Private。在改回之前不要再貼經歷。
- 助理開始改 `junyanzh/ai-career-framework` 或範本庫：請它停止。

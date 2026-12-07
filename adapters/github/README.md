# GitHub 後端

五條初始化路徑寫在 [paths.md](paths.md)。不要 Fork 公開儲存庫。

## 這支指令做什麼

`init-workspace.sh` 把 `workspace-template` 複製到你指定的空資料夾，寫入新的 `workspace_id` 與 `backend: github`。它把 `visibility_check` 留在 `not_checked`，不會把工作區標成已經確認的私人。

它不會執行 `git push`，不會建立 GitHub 儲存庫，也不會呼叫範本 API。

## 用法

```bash
bash adapters/github/init-workspace.sh ~/my-career-workspace
```

目標資料夾必須是空的，或不存在。已有內容時會停止，避免覆蓋。

## 接著你要做的

1. 在你的帳號建立 **Private** 儲存庫。不要 Fork。
2. 若要把這個資料夾放上去，推送到那個新儲存庫，不是推送到公開框架。
3. 打開網頁，確認擁有者是你，而且標示是 Private。
4. 請助理把 `visibility_check` 改成實際看到的結果。
5. 再開始放入個人經歷。

不會用指令時，改走 [快速開始](../../docs/quick-start-github.md) 的連線路徑。

# GitHub 後端

## 這支指令做什麼

`init-workspace.sh` 把 `workspace-template` 複製到你指定的資料夾，寫入新的 `workspace_id`、`backend: github` 和日期。它不會執行 `git push`，不會建立 GitHub 儲存庫，也不會把任何東西設成公開。

## 用法

```bash
bash adapters/github/init-workspace.sh ~/my-career-workspace
```

目標資料夾必須是空的，或不存在。

## 接著你要做的

1. 在 GitHub 建立 **Private** 儲存庫。
2. 把這個資料夾推進去。
3. 打開網頁確認標示是 Private。
4. 再開始放入個人經歷。

不會用指令時，改走 `docs/quick-start-github.md`，請助理用網站操作。

## 版本

檔案的歷史是 Git 提交。已送出的履歷另外用 `content_sha256` 凍結，避免只有提交紀錄、正文卻被改掉而沒人發現。

# GitHub 快速開始

適合已經有 GitHub 帳號的人。你的職涯儲存庫必須是私人的。

## 你要準備

- 一個 GitHub 帳號。
- 一個能讀公開網頁的 AI 助理。若它還能建立儲存庫，初始化會少幾個手動步驟。
- 不需要先學會 Git 指令。需要下指令時，文件會寫出完整句子，或改走網頁操作。

## 貼給 AI 的提示詞

```text
請讀取 https://github.com/junyanzh/ai-career-framework 的 README、docs/quick-start-github.md 和 workspace-template。

幫我做這些事：
1. 若我已經有私人職涯儲存庫，先讀它，不要重建。
2. 否則用你做得到的方式，建立一個新的私人儲存庫。名稱由我決定，預設可用 my-career-workspace。
3. 只放入該框架 workspace-template 的內容。設定檔的 backend 寫 github，workspace_id 用新的 ws- 識別碼，visibility 維持 private。
4. 不要放入框架的 examples、tests 或任何我尚未提供的個人經歷。
5. 完成後打開儲存庫設定，確認它是 Private。把網址給我。
6. 若你無法建立儲存庫，停在這一步，告訴我要在 GitHub 網頁按哪些按鈕，等我把新的私人儲存庫網址給你再繼續。
7. 確認是私人的之後，再開始匯入履歷或詢問經歷。

不要把我的資料提交到 junyanzh/ai-career-framework。
```

## 助理做不到時，自己用網頁建立

1. 打開 <https://github.com/new>。
2. 儲存庫名稱填你記得住的英文，例如 `my-career-workspace`。
3. 選擇 Private。
4. 先不要勾選加入 README 也可以；若網頁要求初始檔，可以只留一個 README。
5. 建立後，把網址貼給 AI，請它依 `workspace-template` 補上資料夾。
6. 再次確認頁面上寫著 Private。

若你會用終端機，也可以在自己的電腦執行框架裡的：

```bash
bash adapters/github/init-workspace.sh ~/my-career-workspace
```

這個指令只在你的電腦產生資料夾，不會自動上傳，也不會把儲存庫改成公開。上傳時請建立私人儲存庫再推送。

## 完成的樣子

私人儲存庫裡有 `facts/`、`guidelines/`、`targets/`、`interview-prep/`、`job-tracker/`、`resumes/`、`renderer/`、`templates/`、`workspace-state/`、`archive/`，以及 `AGENTS.md` 和 `workspace-config.yaml`。

## 常見停住的地方

- 助理說沒有權限：用上面的網頁步驟自己建立，再把網址給它。
- 不小心建成公開：立刻到 Settings → General → Danger Zone 改為 Private，並假設貼上過的內容已經曝光，改寫不宜公開的段落。
- 助理開始改 `junyanzh/ai-career-framework`：請它停止。那是公開框架，不是你的工作區。

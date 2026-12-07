# GitHub 快速開始

你的職涯儲存庫必須在你自己的帳號下，而且是 Private。你不需要先學會 Git。

完整的五條路徑在 [adapters/github/paths.md](../adapters/github/paths.md)。請助理先讀 [START-HERE.md](../START-HERE.md) 的提示詞，再依它現在有的工具選一條。不要 Fork。

## 現在就能用的做法

範本庫 `junyanzh/ai-career-workspace` 還沒有建立之前，路徑 A、B、C 不能用。請走下面其中一種。

### 助理有 GitHub 連線、沒有終端機

1. 你打開 https://github.com/new
2. 名稱可用 `my-career-workspace`，選 Private，建立。
3. 把網址給助理。
4. 請它只把框架的 `workspace-template/` 寫進這個儲存庫，然後告訴你頁面上是不是 Private、擁有者是不是你。
5. 兩件都對了，才把舊履歷給它。

### 你願意在自己的電腦產生資料夾

```bash
bash adapters/github/init-workspace.sh ~/my-career-workspace
```

這個資料夾還不是 GitHub 上的儲存庫。上傳時請建一個新的私人儲存庫。指令不會幫你確認 Private。

## 範本庫上線之後

助理可以改用 https://github.com/junyanzh/ai-career-workspace/generate ，或在已有連線時呼叫範本 API。那時候你仍然只要選 Private 並把網址交回去，不必逐一複製檔案。

## 完成的樣子

你有一個自己的私人儲存庫網址。裡面有 `facts/`、`guidelines/`、`AGENTS.md`、`workspace-config.yaml`。設定裡的 `visibility_check.method` 不是 `not_checked`，而且你親眼看過頁面上的 Private。

## 停住時

- 助理要你貼權杖：拒絕。
- 儲存庫是公開的：先改回 Private，並假設已經公開的內容被複製過。在改回 Private 之前不要再貼經歷。
- 助理開始改 `junyanzh/ai-career-framework`：請它停止。

# 從這裡開始

你不需要會 Git，也不需要看得懂 YAML。把下面這段話交給你的 AI 助理即可。助理要先讀公開框架，再在你自己的 GitHub 或 Google 雲端硬碟建立私人工作區。

作者：Zhuang Junyan（GitHub：`junyanzh`）

## 第一次使用

1. 決定資料放在 GitHub，還是只放在 Google 雲端硬碟。還沒決定也可以，助理會先問這一件事。
2. 複製下方的提示詞，連同這個網址一起給助理：https://github.com/junyanzh/ai-career-framework
3. 等助理把私人工作區的網址給你，並請你自己看過它是不是私人的。
4. 確認之後，再把舊履歷交給它，或讓它一題一題問你。

## 已經有工作區

把工作區網址和同一段提示詞交給助理。它應該繼續用原來的工作區，不要再建一個，也不要蓋掉已經寫下的經歷。

## 使用 GitHub

直接打開 https://github.com/junyanzh/ai-career-workspace/generate ，選你的帳號、名稱和 Private。不要 Fork。細節在 [GitHub 快速開始](docs/quick-start-github.md)。

## 只用 Google 雲端硬碟

不需要 GitHub 帳號。請助理讀 [雲端硬碟快速開始](docs/quick-start-google-drive.md)。

## 讀不到儲存庫的 AI

Claude Code 與 ChatGPT 通常可以直接讀這個網址。Gemini 與 Perplexity 常常不行。請把 [prompts/offline-bootstrap.md](prompts/offline-bootstrap.md) 整篇貼給它們。

只能讀網頁、不能寫入你的私人庫的 AI，可以產生文字，但你要自己存檔。

匯入舊履歷之前，先拿掉客戶名稱與內部數字。私人儲存庫不代表雇主允許你把這些內容交給外部 AI。

## 給 AI 的入口

助理要讀的順序是：這份檔、[README](README.md)、[初始化提示詞](prompts/initialize-workspace.md)、[作業說明](AGENTS.md)。

## 複製給 AI 的提示詞

```text
請用 https://github.com/junyanzh/ai-career-framework 幫我建立或接上私人職涯工作區。GitHub 請先向 API 確認 https://github.com/junyanzh/ai-career-workspace 存在、is_template 為真、檔案齊全，再用 https://github.com/junyanzh/ai-career-workspace/generate 。確認是我的私人空間之前不要寫入個人經歷。不要 Fork，也不要覆蓋已有檔案。
```

需要逐步說明時，用同一套規則的長版：[prompts/bootstrap-prompt.txt](prompts/bootstrap-prompt.txt)。短版沒有少掉「先檢查範本庫、用 generate、不 Fork、不覆蓋、先確認私人」。

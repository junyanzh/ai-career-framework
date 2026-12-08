# 從這裡開始

你不需要會 Git，也不需要看得懂 YAML。這是一套方法，不是必須安裝的軟體。你可以直接使用完整範本，也可以讓自己的 AI 參考 [核心心法](METHODOLOGY.md) 後，自行設計適合你的系統。

作者：Zhuang Junyan（GitHub：`junyanzh`）

想讀完整方法、而不必讀整個儲存庫：公開頁已於 2026-12-08 部署，可公開讀取，網址是 https://junyanzh.github.io/ai-career-framework/ 。離線檔是 [docs/ai-career-guide.txt](docs/ai-career-guide.txt)，說明原文是 [AI-CAREER-GUIDE.md](AI-CAREER-GUIDE.md)。想用完整框架，仍讀本儲存庫。已經有私人工作區就繼續用，不要重建。

## 第一次使用

1. 複製下方的提示詞給你的 AI。已經有工作區就告訴它位置或提供文件。
2. 從下列三種方式選一種；不確定時讓 AI 依你的需要推薦，不用先學任何新工具。
3. 確認資料的私人保存方式及 AI 實際權限，然後提供已移除不宜分享資訊的舊履歷，或讓 AI 一題一題問你。

| 選項 | 適合誰 |
| --- | --- |
| A：完整 GitHub 範本 | 希望直接採用我們的架構及版本管理 |
| B：完整 Google 雲端硬碟範本 | 希望使用我們的完整架構，但不需要 GitHub |
| C：自由設計 | 希望先用現有工具、少量文件或單一筆記開始，再逐步增加功能 |

C 可以使用 GitHub、Google 雲端硬碟或其他適合的私人儲存方式；不要求建立完整範本、不要求安裝工具，也不要求任何固定欄位。沒有連線的 AI 可以協助整理可自行保存的文件。

## 已經有工作區

把工作區網址和同一段提示詞交給助理。它應該繼續用原來的工作區，不要再建一個，也不要蓋掉已經寫下的經歷。

## A：使用完整 GitHub 範本

直接打開 https://github.com/junyanzh/ai-career-workspace/generate ，選你的帳號、名稱和 Private。不要 Fork。細節在 [GitHub 快速開始](docs/quick-start-github.md)。

## B：使用完整 Google 雲端硬碟範本

不需要 GitHub 帳號。請助理讀 [雲端硬碟快速開始](docs/quick-start-google-drive.md)。

## C：自由設計

請 AI 讀 [核心心法](METHODOLOGY.md) 和 [自由採用指引](prompts/adaptive-adoption.md)。也可以只把核心心法全文貼給 AI，不必讀取其他文件。從一份包含事實、個人規則、職涯機會及產出的私人筆記開始即可，等有需求再拆分。

## 讀不到儲存庫的 AI

AI 的讀取能力取決於當下工具及權限。若 Gemini、Perplexity 或其他 AI 讀不到 Repo，請把 [核心心法](METHODOLOGY.md) 或 [離線貼上說明](prompts/offline-bootstrap.md) 全文貼給它。

只能讀網頁、不能寫入你的私人庫的 AI，可以產生文字，但你要自己存檔。

匯入舊履歷之前，先拿掉客戶名稱與內部數字。私人儲存庫不代表雇主允許你把這些內容交給外部 AI。

## 給 AI 的入口

助理先讀這份檔、[核心心法](METHODOLOGY.md) 與 [作業說明](AGENTS.md)。若選 A 或 B，再讀 [初始化提示詞](prompts/initialize-workspace.md)；若選 C，讀 [自由採用指引](prompts/adaptive-adoption.md)。

## 給讀公開頁的提示詞

公開頁已於 2026-12-08 可讀。這個 AI 若讀不到網頁，把離線指南交給它。

```text
請閱讀以下 AI Career Framework 指南：
https://junyanzh.github.io/ai-career-framework/
理解其職涯知識管理方法、資訊分類、元件關係、履歷寫作原則及 AI 協作方式。
你不需要 Clone、Fork 或閱讀整個 GitHub Repository。
請根據我的職涯背景、現有工具、使用習慣及你實際具備的能力，協助我選擇完整 GitHub 範本、完整 Google Drive 範本，或自行設計適合我的架構。
如果你無法完整讀取頁面，請告訴我，我會提供離線指南文件。
```

## 複製給 AI 的提示詞

```text
請參考 https://github.com/junyanzh/ai-career-framework 的職涯知識管理心法，先了解我是否已有工作區，並讓我選擇 A：完整 GitHub 範本、B：完整 Google 雲端硬碟範本、C：自由設計（可沿用現有工具）。不確定時先推薦最簡單的方式，不要強制複製架構。只有選 A 才向 GitHub API 確認範本存在、is_template 為真、檔案齊全，再用 https://github.com/junyanzh/ai-career-workspace/generate 或適合的初始化路徑。確認私人權限之前不要寫入個人經歷；不要 Fork，不要覆蓋已有檔案。若讀不到框架，請依事實、個人規則、職涯機會、產出四類資訊分開管理，不虛構經歷，保留重要版本，並讓我選擇自己的方式。
```

需要逐步說明時，用同一套規則的長版：[prompts/bootstrap-prompt.txt](prompts/bootstrap-prompt.txt)。長版保留完整範本的檢查步驟；自由設計不必照抄這些步驟。

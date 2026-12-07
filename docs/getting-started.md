# 開始使用

你不需要先學會寫程式。你需要一個願意讀取文件的 AI 助理，以及一個只放職涯資料的私人位置。

## 你會得到什麼

一個分成幾類的職涯資料夾：事實、寫作規則、目標職缺、履歷版本、應徵紀錄、面試準備。履歷是從事實選出來的，不是反過來改事實。

## 先做一個決定

入口只有一份：[START-HERE.md](../START-HERE.md)。GitHub 與 Google 雲端硬碟走同一段提示詞，再由助理依工具選擇做法。

- 有 GitHub 帳號：看 [GitHub 快速開始](quick-start-github.md)。不要 Fork。
- 只用雲端硬碟：看 [Google 雲端硬碟快速開始](quick-start-google-drive.md)。
- 已經有工作區：把網址交給助理，不要重建。

提示詞的原文在 [prompts/bootstrap-prompt.txt](../prompts/bootstrap-prompt.txt)。不要改用較短的另一段，以免少了私人檢查。

## 詞彙

| 詞 | 意思 |
| --- | --- |
| 工作區 | 只放你職涯資料的私人儲存庫或雲端硬碟資料夾 |
| 事實 | 你確認過、可以當證據的經歷 |
| 主張 | 事實裡的一句可檢查的話，有自己的編號 |
| 目標職缺 | 你正在看的一個工作機會，含對方的原文 |
| 履歷版本 | 針對某個職缺寫出的一版履歷，不是事實本身 |
| 後端 | 檔案實際存放的地方，目前支援 GitHub 與 Google 雲端硬碟 |

更完整的欄位說明在 [資料模型](data-model.md)。

## 接下來常見的四件事

1. 匯入舊履歷：[prompts/import-existing-resume.md](../prompts/import-existing-resume.md)
2. 沒有舊履歷，讓 AI 一題一題問：[prompts/career-discovery.md](../prompts/career-discovery.md)
3. 貼上職缺：[prompts/analyze-job-description.md](../prompts/analyze-job-description.md)
4. 產生針對該職缺的履歷：[prompts/generate-targeted-resume.md](../prompts/generate-targeted-resume.md)

## 這個框架不會做的事

- 不會在你還沒確認時，把舊履歷的每一句當成真的。
- 不會為了符合職缺而發明經歷。
- 不會自動替你送出應徵或寄信。
- 不會要求你的工作區公開。

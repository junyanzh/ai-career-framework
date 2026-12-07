# renderer：履歷呈現

## 這是什麼

把 `resume.md` 轉成兩種衍生檔的腳本：給人看的 HTML，以及文字順序清楚的純文字。

## 為什麼存在

內容和版面分開。你改事實或句子時改 Markdown；需要看 A4 版面時再產生 HTML。

## 何時使用

一版履歷的 Markdown 寫好之後。凍結的是 Markdown 本文與雜湊，不是 HTML。HTML 可以從同一份 Markdown 再產生。

## 這版做得到什麼

| 方式 | 狀態 |
| --- | --- |
| Markdown 履歷，可直接閱讀或貼進 Google 文件 | 已可使用，不需要這個腳本 |
| `render_resume.py` 產生 HTML 與 `resume-ats.txt` | 已可使用，需要本機 Python 3 與 PyYAML |
| 用瀏覽器開啟 HTML 後列印成 PDF | 文件步驟，沒有附上獨立的 PDF 引擎 |
| DOCX、LaTeX | 尚未實作 |

## 不該放什麼

不要把只有這個資料夾才看得到的經歷當成事實。不要在腳本裡寫死個人姓名。

## 怎麼執行

```bash
python3 renderer/render_resume.py resumes/某個目標/v1/resume.md
```

輸出寫在該版本資料夾的 `resume.html` 與 `resume-ats.txt`。腳本不會改 `resume.md`。

HTML 使用可選取的文字、單欄、A4 頁面邊界，以及支援繁體中文的字型順序：Noto Sans TC、蘋方、微軟正黑體。沒有安裝這些字型時，瀏覽器會改用系統字型。

## 誰負責

框架維護這個基礎腳本。你的工作區可以改 CSS 字串，但不要把「已能匯出 DOCX」寫進說明，除非你真的加了並驗證那個功能。

## 人要怎麼用

不會下指令時，把 Markdown 貼給 AI，請它在你的電腦執行上面的指令，或直接把 Markdown 貼進 Google 文件。

## AI 要怎麼用

只在使用者要看版面或要純文字檔時執行。執行後把產生的檔案路徑告訴使用者。不要把 HTML 裡的句子回寫成事實。

## 怎麼檢查

腳本印出的 SHA-256 應與已凍結履歷的 `content_sha256` 相同。不相同就不要把該版繼續標成已凍結。

## 虛構例子

林可恩的 `resumes/harbor-pm/v2/resume.md` 可用這個腳本產生 HTML。版面是否剛好兩頁，要人眼看過，腳本不保證頁數。

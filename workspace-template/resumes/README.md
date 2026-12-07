# resumes：履歷版本

## 這是什麼

依目標職缺分開的履歷產出。它們是衍生檔，不是事實。

## 為什麼存在

同一個事實面對不同職缺會有不同的取捨。版本要留得下來，尤其是已經送出的那一版。

## 何時建立

定位確定、而且你要一份可以閱讀的履歷時。不要在事實還幾乎是空的時候直接產生「完整履歷」。

## 應該放什麼

```text
resumes/<目標>/v1/resume.md
resumes/<目標>/v1/resume.html      由腳本產生，可選
resumes/<目標>/v1/resume-ats.txt   由腳本產生，可選
```

`resume.md` 開頭記錄版本、審閱狀態、是否送出、證據編號，以及凍結時的本文雜湊。

審閱狀態：`draft`、`in_review`、`approved`、`submitted`。

## 不該放什麼

不要把只有職缺裡看過、事實檔沒有的技能寫進來。不要在 `submitted` 且已凍結的檔案上繼續改句子。

## 欄位

見 `templates/resume-version.md`。列點若引用主張，在該列結尾用 `<!-- evidence: clm-編號 -->`。這個註記不會出現在給人看的 HTML 正文裡，但檢查程式會讀它。

## 關係

內容來自 `facts/`，取捨來自 `targets/` 的定位，語氣來自 `guidelines/`。送出哪一版寫在 `job-tracker/`。

## 誰負責

AI 可以起草到 `draft`。標成 `approved` 或 `submitted` 之前必須你看過。送出事實也必須你確認。

## 人要怎麼改

改 Markdown。要看版面時再跑渲染腳本。不想裝工具時，把 Markdown 貼進 Google 文件即可。

## AI 要怎麼讀

讀定位和事實，不要讀另一個職缺的履歷來複製句子。可以參考用語，不可把那份履歷當成新證據。

## AI 要怎麼寫

永遠寫新版本資料夾。若要凍結，先算本文雜湊再寫入 `content_sha256`，並把 `submission.immutable` 設為 true。

## 怎麼檢查

已核准版本的每個證據註記都指向 `confirmed` 或 `estimate`。約數主張的句子含有「約」。凍結版本的雜湊與本文一致。

## 虛構例子

林可恩的港灣軟體 v2 已標成送出。後來若要改 Salesforce 那類缺口的寫法，應建 v3，不改 v2。

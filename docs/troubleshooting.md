# 排解問題

## 助理說初始化完成，但你看不到檔案

請它列出每一個資料夾的連結或路徑。對不到 [工作區範本](../workspace-template/README.md) 的項目就還沒完成。不要繼續寫履歷。

## 助理沒有寫入權限

它應該停下來說明缺的權限，並給你手動步驟。你建立好私人位置後，把連結給它再繼續。這不是失敗的職涯資料，只是還沒寫入。

## 儲存庫變成公開

到 GitHub 的 Settings 把儲存庫改回 Private。已經公開過的內容要假設被複製過。把不該公開的細節從事實檔改寫或移除，並記得舊的提交紀錄可能還在。必要時建立新的私人儲存庫，只放入可以留下的內容。

## 同一段經歷出現兩次

請助理搜尋 `facts/projects/` 的標題和組織，合併到既有的識別碼。不要刪掉其中一份裡獨有的、已確認的句子。把重複這件事寫進 `session-log.md`。虛構示範見林可恩的工作紀錄。

## 舊履歷和你現在說的不一樣

以你最新的明確更正為準，寫進事實檔。舊句子放到 `superseded_claims`，狀態 `contradictory`，`external_use` 設為 `withheld`。然後再改履歷。不要只改履歷。

## 職缺要求你沒有的技能

分析裡該條 `gap_type` 應是 `experience_gap`。履歷不出現這項技能。若你其實做過、只是沒寫進工作區，標成 `documentation_gap`，先補事實。

## 很久沒有回音

狀態維持在目前已知的階段，例如 `applied` 或 `interviewing`。不要改成 `rejected`。`rejected` 只用於對方明文拒絕。

## 兩個 AI 改到同一件事

請後動手的那個重新讀取 `workspace-state/current-state.md` 的 `revision`。若編號變了，把它的修改併進去，不要整檔覆蓋。事實若衝突，兩句都留下，請你決定。

## 換了 AI 產品之後它好像失憶

請新的助理先讀工作區的 `AGENTS.md` 和 `workspace-state/current-state.md`。不要把經歷再貼一次，除非它指出哪個欄位是空的。

## 檢查程式報錯

在框架儲存庫：

```bash
python3 tools/verify_workspace.py 你的工作區路徑
```

它會指出檔案與欄位。常見原因是日期沒有寫成 `2026-04-02`、識別碼有大寫，或履歷引用了不存在的主張。

## 雲端硬碟和這裡的說明對不上

以 `adapters/google-drive/folder-manifest.yaml` 為準核對。1.0.0 沒有自動雙向同步程式。遷移要走 [遷移指南](migration-guide.md) 的打包檔。

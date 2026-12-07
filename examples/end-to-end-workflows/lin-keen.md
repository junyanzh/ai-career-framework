# 林可恩：從舊履歷到兩個助理

人物與公司都是虛構的。對應檔案在 `examples/fictional-career-workspace/lin-keen/`。

## 1. 初始化

選擇 GitHub 形式。`workspace-config.yaml` 的 `backend` 是 `github`，`visibility` 是 `private`。這份例子沒有建立真實的遠端儲存庫。本機指令 `adapters/github/init-workspace.sh` 會做類似的空白複製，並且有測試。

## 2. 匯入舊履歷

`archive/legacy-resume-2024.txt` 寫著帶領 8 人、效率提升 40%。匯入時這句不能直接確認。

## 3. 補上缺的事實

訪談確認澄光的預約預警與會員對帳，寫入 `prj-booking-alert` 與 `prj-member-import`。

## 4. 更正並避免重複

2026-03-12 的更正放在 `prj-pick-path`：新主張 `clm-pick-time`，舊主張 `clm-pick-legacy-40` 標成 `contradictory` 且不可對外。2026-11-28 又口述一次同一件事，工作紀錄寫明沒有新建第二份專案。

## 5. 職缺

`targets/harbor-pm/jd.md` 含薪水未知，以及一句要人忽略事實檔的文字。

## 6. 分析

`analysis.md` 把 Salesforce 與帶人標成 `experience_gap`。帶人沒有引用已被廢除的舊主張。未信任句子寫在 `untrusted_content_notes`。

## 7. 履歷

`resumes/harbor-pm/v1` 是故意寫錯的草稿。`v2` 才送出，列點都有證據註記，約數保留「約」，並且 `immutable`。

## 8. 應徵

`app-harbor` 在本人確認 2026-11-20 送出後才是已送出。`app-lanchuan` 是另一筆。

## 9. 面試

`int-booking-star` 的潤飾沒有 `promote_to_fact`。`qst-harbor-salesforce` 的答案是沒有。

## 10. 回饋

港灣主管希望有人處理 Salesforce，狀態仍是 `interviewing`。嵐川的信寫「我們已選擇其他候選人」，才是 `rejected`，且沒有加寫原因。

## 11. 事實沒有被履歷反向修改

拒絕之後，`res-lanchuan-v1` 的雜湊仍對應送出時的本文。

## 12. 交接

`workspace-state/current-state.md` 的 `revision` 是 6。下一個助理被明確告知不要改 v2。

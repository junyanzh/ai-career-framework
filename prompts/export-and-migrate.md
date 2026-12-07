# 匯出與遷移

## 目的

把工作區換成另一個存放處，同時保住識別碼、查核狀態和已凍結履歷的本文。

## 何時使用

從 GitHub 改到雲端硬碟，或反向；或只是要一份備份。

## 需要的輸入

目前的工作區位置，以及新的私人位置。

## 可選輸入

是否保留舊位置當備份。建議保留，直到新位置檢查通過。

## 開始前要讀

`docs/migration-guide.md`、`workspace-config.yaml`、`adapters/README.md`。

## 步驟

1. 在舊位置執行 `python3 tools/export_bundle.py <工作區> <打包檔>`。打包檔含個人資料，不要上傳到公開框架。
2. 建立新的私人位置，不要先刪舊的。
3. GitHub 形式用 `python3 tools/import_bundle.py` 還原，再跑 `tools/verify_workspace.py`。
4. 雲端硬碟形式請有權限的助理依打包檔建立文件與試算表，欄位鍵不改。
5. 核對每一個 `prj-`、`clm-` 的 `verification.status` 還在。
6. 已凍結履歷的 `content_sha256` 必須相同。不同就停下來。
7. 更新 `backend` 與 `migration_history`。
8. 使用者確認後，舊位置改為只讀備份，而不是兩邊同時編輯。

## 人必須確認

新位置是私人的，以及檢查結果他看得懂。

## 要更新的檔

新位置的整份工作區，加上設定裡的遷移紀錄。

## 預期產出

一份可用的新工作區，以及尚未刪除的舊備份。

## 出錯時

檢查失敗就不要刪舊資料。雲端硬碟沒有權限時，至少把打包檔存在使用者指定的私人位置。

## GitHub

還原後的資料夾推送到新的私人儲存庫。不要推送到 `ai-career-framework`。

## Google 雲端硬碟

Markdown 變成文件，CSV 變成試算表。Git 的舊提交不會自動出現在文件歷程裡，這點要告訴使用者。

## 虛構例子

林可恩的打包檔裡，`clm-pick-time` 仍是 `estimate`，被取代的 40% 主張仍是 `contradictory`。遷移沒有把舊句洗掉。

## 複製給 AI 的提示詞

```text
請幫我把職涯工作區遷移到我指定的另一個私人位置。先依 docs/migration-guide.md 匯出打包檔，不要上傳到公開儲存庫。還原後檢查識別碼、查核狀態和已凍結履歷的雜湊。雜湊不同就停止。更新 backend 和 migration_history。在我確認前，不要刪除原來的工作區，也不要在兩個地方同時改事實。
```

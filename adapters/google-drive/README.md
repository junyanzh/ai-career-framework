# Google 雲端硬碟後端

雲端硬碟與 GitHub 一樣是正式存放處。它沒有 Git 提交。你用文件的版本歷程、變更紀錄，以及送出履歷時另存的凍結副本。

## 1.1.0 這支程式寫了什麼

`initialize.gs` 會：

- 尋找或建立「我的 AI 職涯工作區」。
- 已有 `workspace_id` 仍會對照清單，只建立缺少的檔。除了工作區索引，不改既有內文。
- 依 `folder-manifest.json` 建立缺少的資料夾、Google 文件、試算表與索引。
- 文件內容從公開框架的 `workspace-template/` 讀取，因此與 GitHub 形式是同一套文字。
- 已存在的檔案略過，不覆蓋。
- 分享若不是私人，就停止。程式裡沒有 `setSharing`。

作者沒有在真實雲端硬碟執行過它。本機測試只檢查清單與範本一致，以及「已有工作區就不要重建」的判斷。

## 清單

`folder-manifest.yaml` 與 `folder-manifest.json` 由 `python3 tools/drive_init_plan.py --write` 從 `workspace-template/` 產生。不要只改其中一份。

## 失敗後再跑

再執行一次。缺少的項目會補上，已有的檔案保持原樣。多個同名根資料夾時會停止，請使用者指定是哪一個。

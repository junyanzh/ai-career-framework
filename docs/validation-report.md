# 驗證報告

## 1.2.0

版本 1.2.0。標籤將由維護者在合併後建立，這裡不把標籤當成已經存在。GitHub Pages 已於 2026-12-08 由維護者啟用（Deploy from a branch，`main`，`/docs`）。公開指南、自由採用、補洞訪談與交接包都收在這個版本。沒有改資料模型、範本或工具。

| 情境 | 等級 | 說明 |
| --- | --- | --- |
| 靜態頁與純文字和指南一致 | Actually tested | `python3 tools/build_guide_site.py --check` |
| 新提示詞的相對連結、繁體字抽查、既有測試 | Actually tested | `python3 -m unittest discover -s tests` |
| 補洞訪談是否真的同時寫出事實與題目、且不用引導式問法 | Simulated | 2026-12-08 由 Grok 子代理照 `prompts/jd-gap-interview.md` 整輪重跑。人物是虛構的陳品妤，職缺是虛構的北岸商行股份有限公司區域營運督導。問了 5 題，含 1 次追問。題目開放、沒有引導。時數這類模糊回答進待確認。「不會樞紐分析」「不控管預算」照原話寫入。摘要後把「大概三位」訂正為「兩位」，舊句留在 `superseded_claims`。不是 ChatGPT、Gemini、Perplexity，也不是真人使用者。更早另有一輪 Claude 子代理的 3 題加 1 次追問，性質相同 |
| 補洞訪談寫出的檔通過工作區檢查 | Simulated | 更早的紀錄：第一輪 11 個結構錯誤（自創欄位、`partial`、舊句缺編號）。補上欄位表後重跑剩 4 個，都是面試題缺 `title`；把 `title` 補進欄位表後，當時是手動加上 `title` 才通過，沒有整輪重跑。本輪整輪重跑 1 次：子代理寫完事實與面試題後沒有手動改檔，接著跑 `python3 tools/verify_workspace.py --profile example`。這一輪錯誤數 0，通過。提示詞的欄位表這次沒有再改 |
| 新版履歷比對是否正確分成四類 | Simulated | 子代理只讀公開頁的純文字，比對虛構新版履歷：措辭變強與業績主張判為衝突，未寫的經歷判為這份沒寫，並交出本次變更。原格式沒有衝突段，已補上 |
| Gemini 或 Perplexity 依交接包格式交出本次變更 | Not tested | 沒有呼叫那些產品 |
| 重新產生 HTML 與 TXT 後與已提交檔案相同 | Actually tested | `python3 tools/build_guide_site.py --check` |
| HTML 為 UTF-8、`lang="zh-Hant"`、主文在原始碼裡、沒有 script | Actually tested | 讀產生檔 |
| 既有 Markdown 相對連結 | Actually tested | 原有連結測試 |
| 既有工作區檢查與初始化測試 | Actually tested | 原有單元測試 |
| 指南是否足夠讓 AI 完成十五項知識作業 | Simulated | 只核對指南裡有對應段落，沒有把指南交給外部 AI |
| 頁面可公開讀取 | Actually tested | 維護者啟用 Pages 後，2026-12-08 對 https://junyanzh.github.io/ai-career-framework/ 與 https://junyanzh.github.io/ai-career-framework/ai-career-guide.txt 皆得到 HTTP 200。當時也用 curl 複核：HTML 標題為「AI 職涯知識管理指南」且有 1 到 15 的目錄，TXT 為可讀的繁體中文。本輪沒有再測這兩個網址 |
| ChatGPT、Claude、Gemini、Perplexity 是否讀完頁面內容 | Not tested | 沒有把頁面交給這些 AI |
| ChatGPT、Claude、Gemini、Perplexity 是否理解正確 | Not tested | 沒有核對它們的回答 |
| ChatGPT、Claude、Gemini、Perplexity 能否讀寫私人工作區 | Not tested | 頁面可讀不代表這些 AI 能寫入使用者的私人空間 |
| 維護者先前回報：generate 可用；雲端硬碟腳本在個人 Gmail 跑通，配額滿時文件建立失敗且不重複資料夾；Claude Code 與 ChatGPT 讀得到儲存庫，Gemini 與 Perplexity 不行 | Not tested | 本輪沒有重跑。自動測試仍未登入 Google，也未代替使用者建立儲存庫 |

## 1.1.2 macOS 與離線貼上

建議版本 1.1.2。尚未打標籤。1.1.1 已發布，範本庫在這次修改前已同步到 `4689a9e`。這次改了 `workspace-template/`，合併後要再跑發布流程，範本庫才會跟上。

| 情境 | 等級 | 說明 |
| --- | --- | --- |
| `init-workspace.sh` 在拒絕 `sed -i` 的假 sed 下仍完成設定 | Actually tested | 單元測試把這種 sed 放在 PATH 最前面。這不是一台真的 Mac |
| 留下 `.init-incomplete` 後再執行，會補上 workspace_id 且不覆蓋其他檔 | Actually tested | 本機 bash |
| 在真實 macOS 上執行初始化 | Not tested | 這台環境是 Linux |
| 離線說明含短提示詞、工作區目錄、客戶名稱提醒 | Actually tested | 與來源檔比對 |
| Python 版本不足時腳本在寫檔前停止 | Actually tested | 用一個假的 python3 |
| 舊 pip 在每種系統上的安裝 | Not tested | 文件寫了虛擬環境與升級 pip，並釘選較舊的純 Python 套件 |
| Gemini 或 Perplexity 實際貼上後的行為 | Simulated | 只檢查文件內容，沒有呼叫那些產品 |

## 1.1.1 冷啟動

建議版本 1.1.1。尚未打標籤。範本庫已存在：https://github.com/junyanzh/ai-career-workspace ，`is_template` 為 true。發布流程曾成功，`TEMPLATE_COMMIT.txt` 在檢查當下是 `33f3c92a434663316aec9a5b4ddac4f79c45fd9a`。這次框架變更合併後，檔案內容會暫時與範本庫不同，直到作者再跑 `publish-workspace-template`。

| 情境 | 等級 | 說明 |
| --- | --- | --- |
| 公開範本庫存在、是 Template、TEMPLATE_COMMIT 為 40 字元、路徑涵蓋本機 workspace-template | Actually tested | `tools/check_template_repo.py --live` 與單元測試會打公開 API |
| 比對函式在缺少 is_template 或缺少檔案時失敗 | Actually tested | 用假資料，不連線 |
| 短提示詞在 README 與 START-HERE 相同，且不含「尚未上線」 | Actually tested | 字串比對 |
| 長提示詞與 initialize-workspace.md 相同 | Actually tested | 字串比對 |
| 已有 workspace_id 仍要補缺少的雲端硬碟檔 | Actually tested | `drive_init_plan.plan` |
| 雲端硬碟分享規則：非 PRIVATE、有其他人或擁有者不符即失敗 | Actually tested | Python 判斷函式。Apps Script 有相同條件，但沒有在 Google 執行 |
| Apps Script 索引含 id 與 url，且不因 workspace_id 提前返回 | Actually tested | 讀程式原文。沒有在雲端硬碟跑 |
| generate 網頁實際建立私人庫 | Not tested | 沒有代替使用者按建立 |
| 範本 API 建立私人庫 | Not tested | 沒有呼叫 generate |
| 雲端硬碟實機續建與分享檢查 | Not tested | 沒有登入 Google |
| 合併後再發布，使範本庫內容與框架一致 | Not tested | 依指示不在合併前跑發布流程 |

## 1.1.0 初始化

以下是 1.1.0 撰寫當下的紀錄。當時範本庫還沒有。現況見上方 1.1.1。

建議版本 1.1.0。尚未打標籤。撰寫當時 `junyanzh/ai-career-workspace` 尚不存在，因此當時凡是依賴它的路徑都不是實測。

| 情境 | 等級 | 說明 |
| --- | --- | --- |
| 本機 init-workspace.sh 產生唯一編號，且不把私人設成已確認 | Actually tested | 單元測試執行指令，並用檢查程式看產出 |
| 目標資料夾已有檔案時拒絕覆蓋 | Actually tested | 第二次執行應失敗 |
| 範本輸出不含虛構人物工作區，且可通過檢查與隱私掃描 | Actually tested | `build_template_export.py` |
| 雲端硬碟清單與 workspace-template 每個檔案一致 | Actually tested | `drive_init_plan.py --check` |
| 已有真實 workspace_id 時計畫為不重建 | Actually tested | `drive_init_plan.plan` |
| 已有檔名時只建立缺少的項目 | Actually tested | 同上 |
| 沒有部署金鑰時發布腳本停止且不連線 | Actually tested | 執行腳本，預期非零結束 |
| 三份入口的初始化提示詞與 `prompts/bootstrap-prompt.txt` 相同 | Actually tested | 字串比對 |
| 提示詞與路徑說明禁止 Fork | Actually tested | 字串比對 |
| AI 用範本 API 建立私人儲存庫 | Not tested | 範本庫不存在，測試沒有呼叫 GitHub |
| 使用者在網頁按 Generate | Not tested | 同上 |
| `gh repo create --template` | Not tested | 沒有執行 |
| 只有連線、把檔案寫進既有私人庫 | Simulated | 程序寫在 paths.md。檔案清單有本機測試，API 寫入沒有 |
| 只有雲端硬碟、Apps Script 寫入完整文件 | Not tested | 程式已寫，沒有登入 Google |
| 雲端硬碟中途失敗後再跑 | Simulated | 本機計畫函式測了略過；Apps Script 沒跑 |
| 已有私人工作區時不重建 | Simulated | 本機計畫函式測了設定文字；沒有真實儲存庫 |
| AI 只有讀取權限 | Simulated | 文件要求停下。沒有關掉寫入權再試 |
| 誤建成公開儲存庫 | Simulated | 文件要求先改回 Private。沒有真的建公開庫 |
| 重複執行本機初始化 | Actually tested | 非空目錄會停止 |
| 範本版本發布到另一個庫 | Not tested | 庫與金鑰都不存在 |
| GitHub 與雲端硬碟清單涵蓋同一套範本檔 | Actually tested | 清單由範本目錄產生並比對 |

1.0.0 的檢查仍在下方，沒有被這張表取代。

## 1.0.0

日期：2026-12-07。框架版本 1.0.0。

## 實際跑過的檢查

在這個工作區執行 `python3 -m unittest discover -s tests`。通過時會涵蓋：

- 空白範本與兩位虛構人物的結構描述、識別碼、應徵欄位與專案索引。
- 履歷本文雜湊與渲染腳本一致。
- 港灣 v2 可產生 HTML 與純文字，正文不含證據註記，也不含 Salesforce。
- 改動已凍結履歷的一個句子後，檢查程式失敗。
- 打包後還原，被取代的舊主張與 `contradictory` 仍在。
- `init-workspace.sh` 寫入 `backend: github` 與 `visibility: private`，且拒絕寫入非空資料夾。
- 兩份職缺的惡意句子留在分析裡，技能與履歷沒有照做。
- 雲端硬碟清單含事實、應徵試算表與變更紀錄；骨架指令沒有呼叫分享。
- 通用隱私掃描：非 `example.com` 信箱、手機格式與常見秘密字樣。
- Markdown 相對連結都指得到檔案。
- 說明檔的抽樣簡體字檢查。
- 把面試中的申請改成 `rejected` 但不設 `outcome_explicit` 時，檢查失敗。

這些是檔案與本機指令。沒有登入 GitHub 代使用者建庫，也沒有登入 Google 雲端硬碟。

## 情境等級

見 [情境對照](../examples/end-to-end-workflows/scenario-matrix.md)。那張表把「程式有跑」和「用虛構檔案示範結果」分開。不要把後者說成整合測試。

## 修正

驗證時發現遷移日期欄位會被 YAML 讀錯，已改為 `recorded_on` 並讓陳品妤的例子通過檢查。其餘失敗會回到測試修正，不在這份報告裡保留已知的紅燈。

## 已知限制

- 沒有 DOCX、LaTeX 或無人值守的 PDF。
- 沒有雲端硬碟的雙向同步程式。`initialize.gs` 只建立骨架，且未經真實帳號執行。
- 檢查程式不會判斷一句中文是否誇大，除非它違反證據編號、約數用詞、凍結雜湊或應徵狀態規則。誇大與否仍要人讀。
- 多個助理的衝突處理是文件程序。沒有鎖檔服務。
- 打包檔含個人資料時必須放在私人位置。

## 尚未實作

自動代投履歷、職缺網站整合、把 Git 提交歷史完整搬進雲端硬碟版本歷程、以及任何需要長期伺服器的功能。

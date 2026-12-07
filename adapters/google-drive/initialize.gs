/**
 * 在你自己的 Google 帳號建立職涯工作區骨架。
 * 不會新增分享，也不會寫入個人經歷。
 * 使用前請閱讀 adapters/google-drive/README.md。
 * 這個框架發布時沒有在真實雲端硬碟執行過這支程式。
 */
function initializeCareerWorkspace() {
  var rootName = "我的 AI 職涯工作區";
  var existing = DriveApp.getFoldersByName(rootName);
  if (existing.hasNext()) {
    throw new Error("已有同名資料夾，已停止，避免覆蓋：" + rootName);
  }

  var root = DriveApp.createFolder(rootName);
  var folders = {
    "事實": root.createFolder("事實"),
    "專案": null,
    "寫作規則": root.createFolder("寫作規則"),
    "目標職缺": root.createFolder("目標職缺"),
    "面試準備": root.createFolder("面試準備"),
    "應徵追蹤": root.createFolder("應徵追蹤"),
    "履歷版本": root.createFolder("履歷版本"),
    "呈現方式說明": root.createFolder("呈現方式說明"),
    "空白格式": root.createFolder("空白格式"),
    "交接狀態": root.createFolder("交接狀態"),
    "歷史材料": root.createFolder("歷史材料")
  };
  folders["專案"] = folders["事實"].createFolder("專案");

  root.createFile("工作區說明", "請依 ai-career-framework 的 workspace-template/README.md 貼上說明。此檔由骨架指令建立，尚無個人經歷。", MimeType.PLAIN_TEXT);
  root.createFile("AI 作業說明", "請貼上 workspace-template/AGENTS.md 的全文。", MimeType.PLAIN_TEXT);
  root.createFile("工作區設定", "schema_version: 1.0.0\nbackend: google_drive\nvisibility: private\n", MimeType.PLAIN_TEXT);

  var sheet = SpreadsheetApp.create("應徵試算表");
  var header = [
    "id", "kind", "company", "position", "requisition_id", "location", "source",
    "status", "submission_confirmed", "application_date", "resume_version_id",
    "recruiter_feedback", "hiring_manager_feedback", "next_action", "follow_up_date",
    "outcome", "outcome_explicit", "rejection_reason_quote", "last_updated", "target_id"
  ];
  sheet.getSheets()[0].getRange(1, 1, 1, header.length).setValues([header]);
  DriveApp.getFileById(sheet.getId()).moveTo(folders["應徵追蹤"]);

  var index = DocumentApp.create("索引");
  var body = index.getBody();
  body.appendParagraph("這份索引由骨架指令建立。");
  body.appendParagraph("根資料夾網址： " + root.getUrl());
  body.appendParagraph("請補上每個文件的連結。不要把資料夾設成知道連結的任何人。");
  DriveApp.getFileById(index.getId()).moveTo(root);

  Logger.log(root.getUrl());
  return root.getUrl();
}

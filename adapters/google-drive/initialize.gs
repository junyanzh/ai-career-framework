/**
 * 在你自己的 Google 帳號建立或續建職涯工作區。
 *
 * 內容從公開框架的 workspace-template 讀取，不在這支程式裡另寫一份資料模型。
 * 已存在的檔案不會覆蓋。已有真實 workspace_id 的工作區會直接交回網址。
 * 不會變更分享對象，也不會把資料夾分享出去。
 *
 * 框架作者沒有在真實雲端硬碟執行過這支程式。能用的是程式裡的判斷；
 * 上線前請自己讀過，並在執行後檢查分享設定。
 */
var FRAMEWORK_REF = "main";
var RAW_ROOT = "https://raw.githubusercontent.com/junyanzh/ai-career-framework/" + FRAMEWORK_REF + "/";
var ROOT_TITLE = "我的 AI 職涯工作區";

function initializeCareerWorkspace() {
  var manifest = JSON.parse(fetchText_("adapters/google-drive/folder-manifest.json"));
  var root = findSingleRoot_();
  assertPrivate_(root);
  var today = Utilities.formatDate(new Date(), "Asia/Taipei", "yyyy-MM-dd");
  var workspaceId = newWorkspaceId_();
  var configFile = findFileByTitle_(root, "工作區設定");
  if (configFile && isExistingWorkspace_(readBody_(configFile))) {
    Logger.log("已有工作區，不重建：" + root.getUrl());
    return root.getUrl();
  }

  var folders = {".": root};
  var created = [];
  manifest.items.forEach(function (item) {
    if (item.kind !== "folder" || item.logical_path === ".") {
      return;
    }
    var parent = folders[parentPath_(item.logical_path)] || root;
    var found = parent.getFoldersByName(item.title);
    if (found.hasNext()) {
      folders[item.logical_path] = found.next();
      return;
    }
    var folder = parent.createFolder(item.title);
    assertPrivate_(folder);
    folders[item.logical_path] = folder;
    created.push(item.title);
  });

  manifest.items.forEach(function (item) {
    if (item.kind === "folder" || item.generated) {
      return;
    }
    var parent = folders[parentPath_(item.logical_path)] || root;
    if (parent.getFilesByName(item.title).hasNext()) {
      return;
    }
    var text = fetchText_("workspace-template/" + item.logical_path);
    if (item.logical_path === "workspace-config.yaml") {
      text = text
        .replace("workspace_id: ws-replace-me", "workspace_id: " + workspaceId)
        .replace("backend: unconfigured", "backend: google_drive")
        .replace("created_on: null", 'created_on: "' + today + '"');
    }
    if (item.logical_path === "workspace-state/session-log.md") {
      text += "\n\n## " + today + "\n\n"
        + "Apps Script 寫入公開範本。請再看一次雲端硬碟的分享是否只有你。"
        + "這支程式在框架發布時沒有被作者實機執行。確認私人之前不要貼上個人經歷。\n";
    }
    var made = writeItem_(parent, item, text);
    assertPrivate_(made);
    created.push(item.title);
  });

  writeIndex_(root, created);
  Logger.log(root.getUrl());
  return root.getUrl();
}

function findSingleRoot_() {
  var found = DriveApp.getFoldersByName(ROOT_TITLE);
  if (!found.hasNext()) {
    var created = DriveApp.createFolder(ROOT_TITLE);
    assertPrivate_(created);
    return created;
  }
  var folder = found.next();
  if (found.hasNext()) {
    throw new Error("有多個同名資料夾，已停止，避免建到錯誤的位置。");
  }
  return folder;
}

function assertPrivate_(item) {
  if (item.getSharingAccess() !== DriveApp.Access.PRIVATE) {
    throw new Error("不是私人的，已停止，不要匯入個人資料：" + item.getName());
  }
}

function findFileByTitle_(folder, title) {
  var found = folder.getFilesByName(title);
  return found.hasNext() ? found.next() : null;
}

function readBody_(file) {
  try {
    return DocumentApp.openById(file.getId()).getBody().getText();
  } catch (err) {
    return file.getBlob().getDataAsString();
  }
}

function isExistingWorkspace_(text) {
  var matched = String(text).match(/workspace_id:\s*(ws-[a-z0-9-]+)/);
  return Boolean(matched) && matched[1] !== "ws-replace-me";
}

function parentPath_(logicalPath) {
  var parts = String(logicalPath).split("/");
  parts.pop();
  return parts.length ? parts.join("/") : ".";
}

function writeItem_(parent, item, text) {
  if (item.kind === "sheet") {
    var spreadsheet = SpreadsheetApp.create(item.title);
    var rows = Utilities.parseCsv(text);
    if (rows.length && rows[0].length) {
      spreadsheet.getSheets()[0].getRange(1, 1, rows.length, rows[0].length).setValues(rows);
    }
    var sheetFile = DriveApp.getFileById(spreadsheet.getId());
    sheetFile.moveTo(parent);
    return sheetFile;
  }
  if (item.kind === "file") {
    return parent.createFile(item.title, text, MimeType.PLAIN_TEXT);
  }
  var doc = DocumentApp.create(item.title);
  doc.getBody().setText(text);
  var docFile = DriveApp.getFileById(doc.getId());
  docFile.moveTo(parent);
  return docFile;
}

function writeIndex_(root, created) {
  var note = created.length ? created.join("\n") : "這次沒有新建檔案。";
  var existing = root.getFilesByName("工作區索引");
  if (!existing.hasNext()) {
    var doc = DocumentApp.create("工作區索引");
    doc.getBody().setText("根資料夾： " + root.getUrl() + "\n\n這次建立：\n" + note + "\n\n不要把資料夾設成知道連結的任何人。");
    DriveApp.getFileById(doc.getId()).moveTo(root);
    return;
  }
  if (!created.length) {
    return;
  }
  try {
    DocumentApp.openById(existing.next().getId()).getBody().appendParagraph("續建補上：\n" + note);
  } catch (err) {
    Logger.log("索引已存在且無法追加，未覆蓋：" + err);
  }
}

function newWorkspaceId_() {
  var alphabet = "abcdef0123456789";
  var id = "ws-";
  for (var i = 0; i < 8; i++) {
    id += alphabet.charAt(Math.floor(Math.random() * alphabet.length));
  }
  return id;
}

function fetchText_(path) {
  var response = UrlFetchApp.fetch(RAW_ROOT + path, {muteHttpExceptions: true});
  if (response.getResponseCode() !== 200) {
    throw new Error("讀取公開範本失敗，已停止：" + path + " HTTP " + response.getResponseCode());
  }
  return response.getContentText();
}

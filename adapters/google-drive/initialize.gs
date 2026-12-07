/**
 * 在你自己的 Google 帳號建立或續建職涯工作區。
 *
 * 已有 workspace_id 不代表初始化完成。每次都對照清單，只建立缺少的檔案。
 * 除了「工作區索引」這份產生的對照表，既有檔案的內文一律不改。
 * 每個資料夾與檔案都要是私人。拒絕 ANYONE、ANYONE_WITH_LINK、DOMAIN、DOMAIN_WITH_LINK。
 * 沒有其他檢視或編輯者。
 * 讀得到擁有者信箱時，必須是目前登入者。
 *
 * 框架作者沒有在真實雲端硬碟執行過這支程式。
 */
var FRAMEWORK_REF = "main";
var RAW_ROOT = "https://raw.githubusercontent.com/junyanzh/ai-career-framework/" + FRAMEWORK_REF + "/";
var ROOT_TITLE = "我的 AI 職涯工作區";
var INDEX_TITLE = "工作區索引";

function initializeCareerWorkspace() {
  var manifest = JSON.parse(fetchText_("adapters/google-drive/folder-manifest.json"));
  var root = findSingleRoot_();
  assertOwnedAndPrivate_(root);
  var today = Utilities.formatDate(new Date(), "Asia/Taipei", "yyyy-MM-dd");
  var workspaceId = newWorkspaceId_();
  var folders = {".": root};
  var links = [linkLine_(".", ROOT_TITLE, root)];
  var created = [];

  manifest.items.forEach(function (item) {
    if (item.kind !== "folder" || item.logical_path === ".") {
      return;
    }
    var parent = folders[parentPath_(item.logical_path)] || root;
    var found = parent.getFoldersByName(item.title);
    var folder = found.hasNext() ? found.next() : null;
    if (!folder) {
      folder = parent.createFolder(item.title);
      created.push(item.logical_path);
    }
    assertOwnedAndPrivate_(folder);
    folders[item.logical_path] = folder;
    links.push(linkLine_(item.logical_path, item.title, folder));
  });

  manifest.items.forEach(function (item) {
    if (item.kind === "folder" || item.generated) {
      return;
    }
    var parent = folders[parentPath_(item.logical_path)] || root;
    var existing = parent.getFilesByName(item.title);
    if (existing.hasNext()) {
      var kept = existing.next();
      assertOwnedAndPrivate_(kept);
      links.push(linkLine_(item.logical_path, item.title, kept));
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
        + "Apps Script 依清單補上缺少的檔案，沒有改既有內文。"
        + "這支程式在框架發布時沒有被作者實機執行。\n";
    }
    var made = writeItem_(parent, item, text);
    assertOwnedAndPrivate_(made);
    links.push(linkLine_(item.logical_path, item.title, made));
    created.push(item.logical_path);
  });

  var index = writeIndex_(root, links);
  assertOwnedAndPrivate_(index);
  Logger.log(root.getUrl());
  Logger.log("這次新建：" + (created.length ? created.join(", ") : "無"));
  return root.getUrl();
}

function findSingleRoot_() {
  var found = DriveApp.getFoldersByName(ROOT_TITLE);
  if (!found.hasNext()) {
    return DriveApp.createFolder(ROOT_TITLE);
  }
  var folder = found.next();
  if (found.hasNext()) {
    throw new Error("有多個同名資料夾，已停止，避免建到錯誤的位置。");
  }
  return folder;
}

function assertOwnedAndPrivate_(item) {
  var access = item.getSharingAccess();
  if (access !== DriveApp.Access.PRIVATE) {
    throw new Error("分享不是私人（含連結或網域）：" + item.getName());
  }
  if (item.getViewers().length || item.getEditors().length) {
    throw new Error("有其他檢視者或編輯者：" + item.getName());
  }
  var me = currentEmail_();
  var owner = ownerEmail_(item);
  if (me && owner && me.toLowerCase() !== owner.toLowerCase()) {
    throw new Error("擁有者不是目前登入者：" + item.getName());
  }
}

function currentEmail_() {
  try {
    return Session.getActiveUser().getEmail() || "";
  } catch (err) {
    return "";
  }
}

function ownerEmail_(item) {
  try {
    var owner = item.getOwner();
    return owner ? owner.getEmail() || "" : "";
  } catch (err) {
    return "";
  }
}

function parentPath_(logicalPath) {
  var parts = String(logicalPath).split("/");
  parts.pop();
  return parts.length ? parts.join("/") : ".";
}

function linkLine_(logicalPath, title, item) {
  return logicalPath + "\t" + title + "\t" + item.getId() + "\t" + item.getUrl();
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

function writeIndex_(root, links) {
  var body = "邏輯路徑\t標題\tid\turl\n" + links.join("\n") + "\n";
  var existing = root.getFilesByName(INDEX_TITLE);
  if (!existing.hasNext()) {
    var doc = DocumentApp.create(INDEX_TITLE);
    doc.getBody().setText(body);
    var created = DriveApp.getFileById(doc.getId());
    created.moveTo(root);
    return created;
  }
  var file = existing.next();
  var opened = DocumentApp.openById(file.getId());
  opened.getBody().setText(body);
  return file;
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

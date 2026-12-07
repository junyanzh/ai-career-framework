#!/usr/bin/env bash
# 在本機建立一份空白職涯工作區。這是路徑 E，不是必要步驟。
# 不會上傳，不會建立 GitHub 儲存庫，也不會把可見性標成已確認的私人。
# 改檔只用 Python，以便 macOS 與 Linux 都能執行。
set -euo pipefail

MARKER_NAME=".init-incomplete"

if [[ $# -ne 1 ]]; then
  echo "用法: bash adapters/github/init-workspace.sh <目標資料夾>" >&2
  exit 1
fi

DEST=$1
SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT=$(cd "${SCRIPT_DIR}/../.." && pwd)
TEMPLATE="${ROOT}/workspace-template"
CONFIG="${DEST}/workspace-config.yaml"
MARKER="${DEST}/${MARKER_NAME}"

if [[ ! -d "${TEMPLATE}" ]]; then
  echo "找不到 workspace-template：${TEMPLATE}" >&2
  exit 1
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "需要 python3，但找不到。尚未寫入任何檔案。" >&2
  exit 1
fi

if ! python3 -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 9) else 1)'; then
  echo "需要 Python 3.9 或更新版本。請執行 python3 --version。尚未寫入任何檔案。" >&2
  exit 1
fi

on_error() {
  echo "初始化未完成。目錄留在 ${DEST}。" >&2
  echo "可再執行同一指令續做；已完成的工作區不會被覆蓋。" >&2
}

stamp_config() {
  python3 - "$CONFIG" "$1" "$2" <<'PY'
import pathlib
import sys

path, workspace_id, created_on = sys.argv[1:]
file = pathlib.Path(path)
text = file.read_text(encoding="utf-8")
out = []
for line in text.splitlines():
    if line.startswith("workspace_id:"):
        out.append(f"workspace_id: {workspace_id}")
    elif line.startswith("backend:"):
        out.append("backend: github")
    elif line.startswith("created_on:"):
        out.append(f'created_on: "{created_on}"')
    else:
        out.append(line)
file.write_text("\n".join(out) + "\n", encoding="utf-8")
PY
}

append_log() {
  local created_on=$1
  local workspace_id=$2
  local log="${DEST}/workspace-state/session-log.md"
  if [[ -f "${log}" ]] && grep -q "init-workspace.sh" "${log}"; then
    return 0
  fi
  cat >> "${log}" <<EOF

## ${created_on}

以 init-workspace.sh 在本機複製範本。backend 設為 github。workspace_id 為 ${workspace_id}。
尚未建立遠端儲存庫。visibility_check.method 仍是 not_checked。
在 GitHub 頁面確認擁有者與 Private 之前，不要寫入個人經歷。
EOF
}

finish_stamp() {
  local workspace_id created_on
  created_on=$(date +%Y-%m-%d)
  if grep -q "^workspace_id: ws-replace-me$" "${CONFIG}"; then
    workspace_id="ws-$(python3 -c 'import secrets; print(secrets.token_hex(4))')"
    stamp_config "${workspace_id}" "${created_on}"
  else
    workspace_id=$(python3 -c 'import pathlib,sys; text=pathlib.Path(sys.argv[1]).read_text(encoding="utf-8");
print(next(line.split(":",1)[1].strip() for line in text.splitlines() if line.startswith("workspace_id:")))' "${CONFIG}")
  fi
  append_log "${created_on}" "${workspace_id}"
  rm -f "${MARKER}"
  trap - ERR
  echo "已建立 ${DEST}"
  echo "workspace_id=${workspace_id}"
  echo "平台私人設定尚未確認。這支指令沒有上傳。"
}

if [[ -e "${DEST}" ]] && [[ -n "$(ls -A "${DEST}" 2>/dev/null || true)" ]]; then
  if [[ -f "${MARKER}" ]]; then
    echo "發現未完成的初始化，接續設定，不覆蓋已複製的檔案。"
    trap on_error ERR
    finish_stamp
    exit 0
  fi
  echo "目標不是空的，已停止，避免覆蓋既有工作區：${DEST}" >&2
  trap - ERR
  exit 1
fi

trap on_error ERR
mkdir -p "${DEST}"
printf '%s\n' "初始化尚未完成。可再執行同一指令。" > "${MARKER}"
cp -R "${TEMPLATE}/." "${DEST}/"
python3 - "${DEST}" <<'PY'
import pathlib, shutil, sys
root = pathlib.Path(sys.argv[1])
for path in root.rglob("__pycache__"):
    if path.is_dir():
        shutil.rmtree(path)
PY
finish_stamp

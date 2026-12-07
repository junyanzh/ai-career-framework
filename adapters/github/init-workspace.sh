#!/usr/bin/env bash
# 在本機建立一份空白職涯工作區。這是路徑 E，不是必要步驟。
# 不會上傳，不會建立 GitHub 儲存庫，也不會把可見性標成已確認的私人。
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "用法: bash adapters/github/init-workspace.sh <目標資料夾>" >&2
  exit 1
fi

DEST=$1
SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT=$(cd "${SCRIPT_DIR}/../.." && pwd)
TEMPLATE="${ROOT}/workspace-template"

if [[ ! -d "${TEMPLATE}" ]]; then
  echo "找不到 workspace-template：${TEMPLATE}" >&2
  exit 1
fi

if [[ -e "${DEST}" ]]; then
  if [[ -n "$(ls -A "${DEST}" 2>/dev/null || true)" ]]; then
    echo "目標不是空的，已停止，避免覆蓋既有工作區：${DEST}" >&2
    exit 1
  fi
else
  mkdir -p "${DEST}"
fi

cp -R "${TEMPLATE}/." "${DEST}/"
find "${DEST}" -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true

WORKSPACE_ID="ws-$(python3 -c 'import secrets; print(secrets.token_hex(4))')"
CREATED_ON=$(date +%Y-%m-%d)
CONFIG="${DEST}/workspace-config.yaml"

sed -i \
  -e "s/^workspace_id: .*/workspace_id: ${WORKSPACE_ID}/" \
  -e "s/^backend: .*/backend: github/" \
  -e "s/^created_on: .*/created_on: \"${CREATED_ON}\"/" \
  "${CONFIG}"

cat >> "${DEST}/workspace-state/session-log.md" <<EOF

## ${CREATED_ON}

以 init-workspace.sh 在本機複製範本。backend 設為 github。workspace_id 為 ${WORKSPACE_ID}。
尚未建立遠端儲存庫。visibility_check.method 仍是 not_checked。
在 GitHub 頁面確認擁有者與 Private 之前，不要寫入個人經歷。
EOF

echo "已建立 ${DEST}"
echo "workspace_id=${WORKSPACE_ID}"
echo "平台私人設定尚未確認。這支指令沒有上傳。"

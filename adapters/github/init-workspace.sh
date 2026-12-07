#!/usr/bin/env bash
# 在本機建立一份空白職涯工作區。不會上傳，也不會建立 GitHub 儲存庫。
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
    echo "目標不是空的，已停止：${DEST}" >&2
    exit 1
  fi
else
  mkdir -p "${DEST}"
fi

cp -R "${TEMPLATE}/." "${DEST}/"

WORKSPACE_ID="ws-$(date +%Y%m%d)-local"
CREATED_ON=$(date +%Y-%m-%d)
CONFIG="${DEST}/workspace-config.yaml"

# 只改設定裡的四行，避免初始化時還要安裝 YAML 套件。
sed -i \
  -e "s/^workspace_id: .*/workspace_id: ${WORKSPACE_ID}/" \
  -e "s/^backend: .*/backend: github/" \
  -e "s/^created_on: .*/created_on: \"${CREATED_ON}\"/" \
  -e "s/^visibility: .*/visibility: private/" \
  "${CONFIG}"

cat >> "${DEST}/workspace-state/session-log.md" <<EOF

## ${CREATED_ON}

以 init-workspace.sh 建立本機工作區。backend 設為 github。尚未建立遠端儲存庫，也尚未確認 GitHub 上的私人設定。
EOF

echo "已建立 ${DEST}"
echo "workspace_id=${WORKSPACE_ID}"
echo "下一步：建立私人 GitHub 儲存庫後再上傳。這支指令沒有上傳。"

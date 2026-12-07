#!/usr/bin/env bash
# 把 workspace-template 推到 junyanzh/ai-career-workspace。
# 權限只靠一把自己的部署金鑰，不使用個人存取權杖。
# 這個腳本在金鑰不存在時會立刻停止，不會連上網路。
# 發布前的自動測試沒有對真實的範本庫執行過這個推送。
set -euo pipefail

ROOT=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
KEY_FILE=${DEPLOY_KEY_FILE:-}

if [[ -z "${KEY_FILE}" || ! -f "${KEY_FILE}" ]]; then
  echo "未設定部署金鑰。請在本機用 DEPLOY_KEY_FILE 指向私鑰，或在 GitHub Actions 設定秘密 WORKSPACE_TEMPLATE_DEPLOY_KEY。" >&2
  echo "不要把金鑰貼到對話裡。" >&2
  exit 1
fi

EXPORT=$(mktemp -d)
trap 'rm -rf "${EXPORT}"' EXIT
COMMIT=$(git -C "${ROOT}" rev-parse HEAD)
python3 "${ROOT}/tools/build_template_export.py" --out "${EXPORT}/tree" --commit "${COMMIT}"
python3 "${ROOT}/tools/verify_workspace.py" "${EXPORT}/tree"
python3 "${ROOT}/tools/privacy_scan.py" "${EXPORT}/tree"

if [[ ! -f "${EXPORT}/tree/AGENTS.md" || ! -f "${EXPORT}/tree/LICENSE" ]]; then
  echo "範本輸出不完整，已停止。" >&2
  exit 1
fi

KNOWN_HOSTS=$(mktemp)
ssh-keyscan -t ed25519 github.com > "${KNOWN_HOSTS}" 2>/dev/null
export GIT_SSH_COMMAND="ssh -i ${KEY_FILE} -o IdentitiesOnly=yes -o UserKnownHostsFile=${KNOWN_HOSTS}"

WORKDIR=$(mktemp -d)
git clone git@github.com:junyanzh/ai-career-workspace.git "${WORKDIR}/repo"
rsync -a --delete --exclude .git "${EXPORT}/tree/" "${WORKDIR}/repo/"
cd "${WORKDIR}/repo"
if git diff --quiet && git diff --cached --quiet && [[ -z "$(git status --porcelain)" ]]; then
  echo "範本庫已與這次輸出相同，沒有新的提交。"
  exit 0
fi
git add -A
git -c user.name="ai-career-framework publish" -c user.email="noreply@users.noreply.github.com" \
  commit -m "同步框架 ${COMMIT} 的工作區範本"
git push origin HEAD:main
echo "已推送到 junyanzh/ai-career-workspace。這不會修改任何人的私人工作區。"

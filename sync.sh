#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

git pull --rebase --autostash
OBS_VAULT="$PWD" python3 tools/progress-widget/pentest-progress.py --update || echo "Счётчики не обновлены"
git add -A

if ! git diff --cached --quiet; then
  git commit -m "vault backup: $(date '+%Y-%m-%d %H:%M:%S')"
fi

git push

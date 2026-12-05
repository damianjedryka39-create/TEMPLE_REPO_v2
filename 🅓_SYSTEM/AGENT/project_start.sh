#!/usr/bin/env bash
set -euo pipefail
agent_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
python3 "$agent_dir/context_view.py" core
exec python3 "$agent_dir/worktree.py" start "$@"

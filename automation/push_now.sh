#!/bin/bash
# Push all current changes right now (same as the nightly job, on demand).
# Usage: bash automation/push_now.sh
DIR="$(cd "$(dirname "$0")" && pwd)"
bash "$DIR/auto_push.sh" 2>&1 | tee -a "$DIR/auto_push.log"

#!/bin/bash
# Retry git push until github.com is reachable. Max ~15 minutes.
cd "D:/kimi-code/云教材skill" || exit 1
for i in $(seq 1 30); do
    echo "=== attempt $i $(date +%H:%M:%S) ==="
    if git ls-remote origin >/dev/null 2>&1; then
        echo "github.com reachable, pushing..."
        if git push -u origin main 2>&1; then
            echo "PUSH_OK"
            exit 0
        fi
    else
        echo "github.com unreachable, waiting 30s"
    fi
    sleep 30
done
echo "PUSH_FAILED after 30 attempts"
exit 1

#!/bin/bash
# slot.sh <command...>: at most 4 browser runs at once on this machine, each at most 110 s
D=/tmp/claude-0/s/031359719018/scratchpad/ow/.slots; mkdir -p $D
for t in $(seq 600); do for i in 1 2 3 4; do exec 9>$D/$i; if flock -n 9; then timeout 110 "$@"; exit $?; fi; done; sleep 0.5; done; echo "no slot"; exit 1

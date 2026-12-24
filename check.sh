#!/usr/bin/env bash
# Fails when a line of notes.txt is longer than 40 characters.
set -euo pipefail
awk 'length($0) > 40 { print "notes.txt:" NR ": " length($0) " characters, the limit is 40"; bad = 1 } END { exit bad }' notes.txt
echo "notes.txt is fine"

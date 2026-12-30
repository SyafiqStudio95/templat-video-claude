#!/usr/bin/env bash
# Mulakan projek video baru.   toolkit/new_project.sh <nama>
set -euo pipefail
NAME=${1:?nama projek}; HERE=$(cd "$(dirname "$0")" && pwd); cd "$(dirname "$HERE")"
[[ $NAME =~ ^[a-z0-9-]+$ ]] || { echo "Guna huruf kecil, nombor dan tanda - sahaja, contoh: botol-sejuk"; exit 1; }
[ ! -e "$NAME" ] || { echo "$NAME sudah wujud. Pilih nama lain."; exit 1; }
hyperframes telemetry disable >/dev/null 2>&1 || true
hyperframes init "$NAME" --example blank --resolution portrait --non-interactive --skip-skills >/dev/null
rm -f "$NAME"/AGENTS.md "$NAME"/CLAUDE.md   # the skill in .claude/skills/edit-video is the guide here
mkdir -p "$NAME"/{tools,assets/video,assets/images,assets/fonts,assets/sfx,grading,transcript}
cp "$HERE"/project-tools/*.py "$NAME/tools/"
cp "$HERE"/aset/fonts/* "$NAME/assets/fonts/"; cp "$HERE"/aset/sfx/* "$NAME/assets/sfx/"
cp "$HERE/edit-mula.json" "$NAME/edit.json"
echo "siap: $NAME/  -> seterusnya: toolkit/prep.sh <folder muat turun> $NAME"

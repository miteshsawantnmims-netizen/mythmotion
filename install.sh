#!/usr/bin/env bash
# Install the mythmotion skills for Claude Code, Cursor, Codex or any agent that reads SKILL.md.
#
#   ./install.sh                  Claude Code, personal   (~/.claude/skills)
#   ./install.sh project          Claude Code, this repo  (./.claude/skills)
#   ./install.sh cursor           Cursor, personal        (~/.cursor/skills)
#   ./install.sh cursor project   Cursor, this repo       (./.cursor/skills)
#   ./install.sh codex            Codex, personal         (~/.agents/skills)
#   ./install.sh codex project    Codex, this repo        (./.agents/skills)
#   ./install.sh --dest DIR       any other skills folder
#   ./install.sh --with-vendor    also install the vendored third-party skills (their own licences)
#   ./install.sh --blender        also install only the vendored Blender and 3D motion skills
#   ./install.sh --list           show what would be installed, change nothing
#
# One line, without cloning:
#   curl -fsSL https://raw.githubusercontent.com/miteshsawantnmims-netizen/mythmotion/main/install.sh | bash -s -- cursor
set -euo pipefail
REPO="${MYTHMOTION_REPO:-miteshsawantnmims-netizen/mythmotion}"

agent=claude; scope=personal; vendor=0; blender=0; list=0; dest=""
while [ $# -gt 0 ]; do
  case "$1" in
    claude|cursor|codex) agent="$1";;
    project) scope=project;;
    personal) scope=personal;;
    --with-vendor) vendor=1;;
    --blender) blender=1;;
    --list) list=1;;
    --dest) dest="$2"; shift;;
    -h|--help) sed -n '2,16p' "$0"; exit 0;;
    *) echo "unknown option: $1" >&2; exit 2;;
  esac; shift
done

here="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" 2>/dev/null && pwd || echo "")"
if [ -z "$here" ] || [ ! -d "$here/skills" ]; then
  # Running from a pipe: fetch a shallow copy first.
  tmp="$(mktemp -d)"; trap 'rm -rf -- "$tmp"' EXIT
  git clone --depth 1 "https://github.com/$REPO.git" "$tmp/mythmotion" >/dev/null 2>&1 \
    || { echo "could not clone https://github.com/$REPO" >&2; exit 1; }
  here="$tmp/mythmotion"
fi

if [ -z "$dest" ]; then
  case "$agent:$scope" in
    claude:personal) dest="$HOME/.claude/skills";;
    claude:project)  dest="$PWD/.claude/skills";;
    cursor:personal) dest="$HOME/.cursor/skills";;
    cursor:project)  dest="$PWD/.cursor/skills";;
    codex:personal)  dest="$HOME/.agents/skills";;
    codex:project)   dest="$PWD/.agents/skills";;
  esac
fi

install_one() {  # $1 = source skill folder, $2 = label
  local n; n="$(basename "$1")"
  if [ "$list" = 1 ]; then echo "would install $2$n -> $dest/$n"; return; fi
  [ -n "$n" ] || return
  rm -rf -- "${dest:?}/$n"; cp -R "$1" "$dest/$n"; echo "installed $2$n"
}

[ "$list" = 1 ] || mkdir -p "$dest"
for d in "$here"/skills/*/; do install_one "${d%/}" ""; done
BLENDER_SETS="el4cteo-blender-skills lobzyjay-motion-design hash7777-blender-motion-graphics gokayfem-procedural-blender-nodes angrypenguinpng-blender-claymation charlie947-motion-graphics"
from=()
if [ "$vendor" = 1 ]; then from=("$here/vendor")
elif [ "$blender" = 1 ]; then for s in $BLENDER_SETS; do from+=("$here/vendor/$s"); done; fi
if [ "${#from[@]}" -gt 0 ]; then
  find "${from[@]}" -name SKILL.md | sort | while read -r f; do
    d="$(dirname "$f")"; n="$(basename "$d")"
    if [ -d "$here/skills/$n" ]; then echo "skipped vendor $n (name taken by a mythmotion skill)"; continue; fi
    install_one "$d" "vendor "
  done
fi
[ "$list" = 1 ] || echo "done -> $dest"

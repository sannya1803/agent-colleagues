#!/usr/bin/env bash
# Privacy check: run before every push of anything you plan to share.
# Looks for emails, home paths, local hostnames, IP addresses and key-like strings.
# Add your own private words (names, machine names, project names) to
# tools/scrub-words.txt, one per line; that file is ignored by git.
# Exit code 1 if anything is found, 2 if the check itself failed.
# Portable: works with GNU tools (Linux) and BSD tools (macOS bash 3.2).
set -u
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)" || exit 2

files=()
while IFS= read -r -d '' f; do
  case "$f" in
    *.png|*.jpg|*.jpeg|*.gif|*.ico|tools/scrub*) continue ;;
  esac
  [ -f "$f" ] && files+=("$f")
done < <(git ls-files -z --cached --others --exclude-standard)
[ ${#files[@]} -gt 0 ] || { echo "scrub: no files found (run inside the repo)"; exit 2; }

found=0
check() {
  local label=$1 pattern=$2 hits rc
  hits=$(grep -nIE -- "$pattern" "${files[@]}"); rc=$?
  if [ $rc -gt 1 ]; then echo "scrub: grep failed on check '$label'"; exit 2; fi
  hits=$(printf '%s\n' "$hits" | grep -vE 'noreply@(anthropic\.com|github\.com)|@users\.noreply\.github\.com|example\.(com|org)' | grep -v '^$')
  if [ -n "$hits" ]; then
    echo "== $label"; echo "$hits"; echo; found=1
  fi
}

check "Email addresses"  '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
check "Home paths"       '(/Users/[A-Za-z]|/home/[a-z]|C:\\Users\\)'
check "Local hostnames"  '[A-Za-z0-9-]+\.(local|lan|internal|home\.arpa)([^A-Za-z0-9-]|$)'
check "IP addresses"     '(^|[^0-9.])(10|172|192)\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}([^0-9]|$)'
check "Key-like strings" '(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[0-9A-Za-z_-]{30,}|xox[abp]-[A-Za-z0-9-]{10,})'

if [ -f tools/scrub-words.txt ]; then
  while IFS= read -r w || [ -n "$w" ]; do
    [ -z "$w" ] && continue
    check "Private word: $w" "$(printf '%s' "$w" | sed 's/[][\.*^$/|()+?{}]/\\&/g')"
  done < tools/scrub-words.txt
fi

if [ $found -eq 0 ]; then echo "scrub: clean"; else echo "scrub: found items above"; exit 1; fi

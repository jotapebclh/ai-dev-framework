#!/usr/bin/env bash
# Identify the staged candidate or compare it with a previously approved snapshot.
# Never stages files, commits, communicates with a remote or grants approval.
set -euo pipefail

fail() {
  printf 'Candidate check failed: %s\n' "$1" >&2
  exit 1
}

if (( $# > 1 )); then
  printf 'Usage: bash .ai/check-candidate.sh ["<branch> <base> <tree>"]\n' >&2
  exit 2
fi

root=$(git rev-parse --show-toplevel) || fail 'run inside a Git worktree'
cd "$root"
branch=$(git symbolic-ref --quiet --short HEAD) || fail 'detached HEAD'
case "$branch" in
  main|master) fail 'use a dedicated task branch' ;;
esac

base=$(git rev-parse --verify HEAD) || fail 'missing base commit'
git diff --quiet --ignore-submodules=none -- || fail 'unstaged changes or unreadable diff'
untracked=$(git ls-files --others --exclude-standard)
[[ -z "$untracked" ]] || fail 'untracked files require review'
tree=$(git write-tree) || fail 'cannot read staged tree'
base_tree=$(git rev-parse --verify "$base^{tree}")
[[ "$tree" != "$base_tree" ]] || fail 'no staged changes'

snapshot="$branch $base $tree"
if (( $# == 1 )); then
  [[ "$1" == "$snapshot" ]] || fail 'candidate changed or approval snapshot is missing'
fi
printf '%s\n' "$snapshot"

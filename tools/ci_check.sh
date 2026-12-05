#!/usr/bin/env bash
# Push the current branch and report what GitHub's Flutter says: errors and warnings from
# `flutter analyze` (filtered by an optional path pattern) and any failing tests.
#   tools/ci_check.sh [path-pattern]      e.g. tools/ci_check.sh lib/town
set -u
pattern="${1:-}"
branch="$(git rev-parse --abbrev-ref HEAD)"
git push -q origin "$branch" 2>&1 | grep -v "repository moved\|Please use\|^remote:\s*$" || true
sha="$(git rev-parse HEAD)"
echo "pushed $sha on $branch; waiting for the check run..."
id=""
for _ in $(seq 1 30); do
  id="$(gh run list --branch "$branch" --workflow check.yml --json databaseId,headSha -q ".[] | select(.headSha==\"$sha\") | .databaseId" | head -1)"
  [ -n "$id" ] && break
  sleep 4
done
[ -z "$id" ] && { echo "no run found"; exit 2; }
gh run watch "$id" --exit-status >/dev/null 2>&1
conclusion="$(gh run view "$id" --json conclusion -q .conclusion)"
gh run view "$id" --log > /tmp/ci_last.log 2>&1
echo "run $id: $conclusion"
echo "--- analyze (errors, warnings$( [ -n "$pattern" ] && echo ", and everything in $pattern"))"
sed 's/^check\tAnalyze\t[0-9TZ:.-]* *//' <(grep -P '^check\tAnalyze\t' /tmp/ci_last.log) \
  | grep -E "^\s*(error|warning|info) •" \
  | grep -vE "deprecated_member_use|unnecessary_import" \
  | awk -v p="$pattern" '/^\s*error •/ {print; next} p != "" && index($0, p) {print; next} /^\s*warning •/ && p == "" {print}' \
  | cut -c1-260 | head -80
echo "--- tests"
grep -P '^check\tTest\t' /tmp/ci_last.log | sed 's/^check\tTest\t[0-9TZ:.-]* *//' \
  | grep -E "Some tests failed|^  /home.*\.dart: |^All tests passed" | head -30

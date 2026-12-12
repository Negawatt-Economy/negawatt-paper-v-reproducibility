#!/usr/bin/env bash
# Create a PRIVATE personal GitHub repository. Does not publish a release or request a DOI.
set -euo pipefail
cd "$(dirname "$0")/.."
OWNER="nigelgrier"
REPO="negawatt-paper-v-reproducibility"
printf 'Paper V research supplement\nTarget: %s/%s (PRIVATE)\n' "$OWNER" "$REPO"
for command in gh git python3 shasum; do
  if ! command -v "$command" >/dev/null 2>&1; then
    echo "Missing command: $command. Install GitHub CLI (gh), Git and Python 3 before rerunning." >&2
    exit 1
  fi
done
if [[ "$(gh api user --jq .login)" != "$OWNER" ]]; then
  echo "GitHub CLI is not authenticated as $OWNER. Run 'gh auth login' with the intended personal account." >&2
  exit 1
fi
if gh repo view "$OWNER/$REPO" --json name >/dev/null 2>&1; then
  echo "STOP: $OWNER/$REPO already exists. No existing repository has been changed." >&2
  exit 1
fi
printf '%s\n' 'Verifying preserved source records...'
echo 'cb6dd0f0a4abc1c04541782337c987e890be22c5939b7daed7cd27cce424be9a  source_records/feasibility_scenarios.csv' | shasum -a 256 -c -
echo '427af84d33855487b6ea46dbb7b70a0de9f5613f05ded5044d8f1976c437214c  source_records/feasibility_summary.json' | shasum -a 256 -c -
python3 scripts/reproduce.py
if [[ ! -d .git ]]; then
  git init -b main
fi
# Do not assign authorship identity; use the user's local git config.
git add README.md LICENCE_DECISION_PENDING.md MANUSCRIPT_DATA_AVAILABILITY_DRAFT.md REPO_SETUP.md .gitignore .github data generated qa scripts source_records
if git diff --cached --quiet; then
  echo 'No content to commit. STOP.' >&2
  exit 1
fi
git commit -m 'Stage Paper V illustrative reproducibility materials (private, no licence)'
gh repo create "$OWNER/$REPO" --private --source=. --remote=origin --push
printf '\nPrivate GitHub repository created: https://github.com/%s/%s\n' "$OWNER" "$REPO"
printf '%s\n' 'No GitHub release, public disclosure, DOI, or licence has been created.'

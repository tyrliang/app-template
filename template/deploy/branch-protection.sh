#!/usr/bin/env bash
# deploy/branch-protection.sh — Configure GitHub branch protection rules for main
#
# Usage:
#   ./deploy/branch-protection.sh
#
# Prerequisites:
#   - gh CLI installed and authenticated (gh auth login)
#   - Admin access to the repository

set -euo pipefail

# ---------------------------------------------------------------------------
# Colors & helpers
# ---------------------------------------------------------------------------
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
BOLD='\033[1m'
NC='\033[0m'

info()    { echo -e "${BLUE}▸${NC} $*"; }
ok()      { echo -e "${GREEN}✓${NC} $*"; }
warn()    { echo -e "${YELLOW}⚠${NC} $*"; }
err()     { echo -e "${RED}✗${NC} $*" >&2; }
die()     { err "$@"; exit 1; }
heading() { echo -e "\n${BOLD}$*${NC}\n"; }

# ---------------------------------------------------------------------------
# Prerequisite checks
# ---------------------------------------------------------------------------
command -v gh &>/dev/null \
    || die "gh CLI not installed. Install: https://cli.github.com/"

gh auth status &>/dev/null 2>&1 \
    || die "Not authenticated with gh. Run: gh auth login"

REPO=$(gh repo view --json nameWithOwner --jq '.nameWithOwner' 2>/dev/null) \
    || die "Not in a GitHub repository. Run from the project root."

heading "Configuring branch protection for ${REPO}:main"

# ---------------------------------------------------------------------------
# Apply protection rules
# ---------------------------------------------------------------------------
info "Setting required status checks, review policy, and push restrictions..."

gh api "repos/${REPO}/branches/main/protection" \
    --method PUT \
    --input - <<'EOF'
{
  "required_status_checks": {
    "strict": true,
    "contexts": [
      "Frontend lint, build & test",
      "Backend lint, syntax check & test"
    ]
  },
  "enforce_admins": false,
  "required_pull_request_reviews": {
    "required_approving_review_count": 1,
    "dismiss_stale_reviews": true
  },
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false
}
EOF

ok "Branch protection configured for main"
echo ""
echo "  Rules applied:"
echo "    • CI must pass before merge (strict — branch must be up-to-date)"
echo "    • Required checks: Frontend lint/build/test + Backend lint/syntax/test"
echo "    • 1 approving review required"
echo "    • Stale reviews dismissed on new push"
echo "    • Force pushes disabled"
echo "    • Branch deletion disabled"
echo "    • Admin enforcement: off (admins can bypass in emergencies)"
echo ""
warn "To verify: gh api repos/${REPO}/branches/main/protection | jq ."

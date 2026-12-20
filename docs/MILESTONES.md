# Milestones

This file mirrors the GitHub Milestones of this repository: Issues → Milestones. Issue and Pull Request numbers link each milestone to the work done. Dates are taken from GitHub.

| Milestone | Goal | Due | State |
|---|---|---|---|
| M1 – Demo and CI baseline | Working demo on `main`, repository with 4 collaborators, GitHub Actions running on every push and PR | 29 Nov 2026 | Closed |
| M2 – Reviewed team features and discussion | Each member merges one reviewed feature PR linked to its issue; integration test; demo rehearsal | 30 Nov 2026 | Open (only #11 left) |
| M3 – Phase 2 | Flask website with HTML/CSS, accounts, per-user data, 2 features per member, UML/SRS, deployment | Set when the official deadline is known | Open |

---

## M1 – Demo and CI baseline (Phase 1)

| Issue | Work | Owner | Closed |
|---|---|---|---|
| #1 | Create team repository and invite collaborators | Youssef | 29 Nov 2026 |
| #2 | Verify GitHub Actions tests on pushes and PRs | Youssef | 29 Nov 2026 |

## M2 – Reviewed team features and discussion (Phase 1)

| Issue | Work | Owner | PR | Closed |
|---|---|---|---|---|
| #3 | Show validated profile summary with the estimate | Youssef | #16 | 30 Nov 2026 |
| #4, #5 | Export history as CSV; test SQLite records, order and empty history | Sherif | #14 | 29 Nov 2026 |
| #6, #7 | Show changed fields between A and B; comparison edge-case tests | Ahmed | #13 | 29 Nov 2026 |
| #8, #9 | Smoker chart; empty-history message on the dashboard | Mahmoud | #15 | 29 Nov 2026 |
| #10 | Test all four features together on `main` | All | — | 20 Dec 2026 |
| #11 | Rehearse the live app and GitHub walkthrough | All | — | Open |

## M3 – Phase 2

Phase 2 rule: every member builds 2 features, each on its own branch, merged into `main` through a reviewed Pull Request after the tests pass.

| Order | Issue | Feature | Owner | Branch | PR | State |
|---|---|---|---|---|---|---|
| 1 | #19 | Move to Flask with HTML/CSS; Estimate page | Youssef | `feature/flask-predict` | #18 | Merged 20 Dec 2026 |
| 2 | #20 | Register, log in, log out, per-user history | Sherif | `feature/auth-history` | #27 | Merged 20 Dec 2026 |
| 3 | #21 | Compare page | Ahmed | `feature/compare-page` | #28 | Merged 20 Dec 2026 |
| 4 | #22, #12 | Per-user dashboard; fix the 1000-row limit bug | Mahmoud | `feature/dashboard` | #29 | Merged 20 Dec 2026 |
| 5 | #23 | What real people like this paid | Youssef | `feature/similar-people` | #30 | Merged 20 Dec 2026 |
| 6 | #24 | Account page and data controls | Sherif | `feature/account` | #32 | Merged 20 Dec 2026 |
| 7 | #25 | About the model page | Ahmed | — | — | To do |
| 8 | #26 | Typical range under each estimate | Mahmoud | — | — | To do |
| — | — | UML diagrams, SRS, technical docs, milestones | Sherif | `docs/uml-srs` | this PR | — |
| — | — | README update and Scrum notes | Youssef | `docs/phase2-readme` | #31 | Open |
| — | — | Live deployment (GitHub Student Developer Pack) and deploy job | Team | — | — | To do |

### Definition of done (every feature)
1. The issue describes the feature and its acceptance criteria.
2. Work is on a `feature/...` branch with the owner's own commits.
3. Tests for the feature are added and the whole suite passes locally and on GitHub Actions.
4. A teammate reviews the Pull Request before it is merged into `main`.
5. The issue is closed by the Pull Request.

# GitHub Repository Setup Checklist

This document lists repository settings that must be configured in GitHub's web interface. Adding files to the repository cannot automatically change every repository-level setting.

## Suggested repository description

`Discrete-event gas station queue simulator using Python, Flask, Poisson arrivals, triangular service times, and FCFS pump allocation.`

## Suggested GitHub topics

Add these topics in **Repository → About → Topics**:

- `discrete-event-simulation`
- `queueing-theory`
- `operations-research`
- `python`
- `flask`
- `simulation`
- `queue-optimization`
- `vercel`
- `modeling-and-simulation`

## Recommended repository settings

1. Keep the repository public only if the team agrees that source code and project material may be public.
2. Keep `main` as the default branch.
3. Enable Issues if the team will track defects and improvements there.
4. Enable Discussions only if the team intends to maintain a public discussion space.
5. After CI has completed successfully, consider protecting `main`:
   - Require pull requests before merging.
   - Require the `Python tests` status checks.
   - Require branches to be up to date before merging.
   - Do not allow force pushes.
6. Enable Dependabot security updates and alerts where available.
7. Review the About description, website URL, and topics.

## Files added for repository automation

- `.github/workflows/tests.yml`: runs Python tests and JavaScript syntax checks on pushes and pull requests.
- `.github/dependabot.yml`: checks pip and GitHub Actions dependencies weekly.
- `.github/ISSUE_TEMPLATE/`: structured bug reports and feature requests.
- `.github/pull_request_template.md`: pull request checklist.
- `CONTRIBUTING.md`: contribution and simulation-integrity rules.
- `SECURITY.md`: private vulnerability-reporting guidance.
- `scripts/publish_github.ps1`: safe Windows PowerShell checks, commit, and push helper.

## License decision

No `LICENSE` file is added automatically. The project owner and all relevant contributors should agree on the intended reuse and redistribution terms before selecting a license. Until then, do not assume the repository grants an open-source license.

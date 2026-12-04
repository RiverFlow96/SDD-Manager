# SDDKit local policy

- Process level: standard; lightweight for minor documentation corrections, strict for security and release changes.
- Required approvals: repository maintainer authorizes scope and merge/release; material scope changes require renewed authorization.
- Tracker: GitHub issues and pull requests; PR records verification evidence.
- Authorization: explicit maintainer instruction; draft documents alone never authorize work.
- Verification: `python -m unittest discover -s tests -v` and applicable CI checks.
- Additional authorization: merge, release, publishing packages, changing repository settings.
- Prohibited: fabricated approvals, secrets in commits, unreviewed destructive updates.

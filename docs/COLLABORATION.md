# Team workflow (Milestone 2 — planned)

- `main`: stable Milestone 1 checkpoint. Do not work directly on it.
- `develop`: integration branch based on the completed checkpoint.
- Tag `milestone-1`: records the exact completed notebook and evidence.

After the repository is successfully published, the owner should invite the other two teammates as collaborators through repository **Settings → Collaborators**; teammates must accept the invitation. The actual member names/handles are not verified and are intentionally not invented.

| Proposed member | Future branch | Planned responsibility |
|---|---|---|
| Member 1 | `feature/data-baselines-classical-models` | Data pipeline, baseline, classical numeric models and validation |
| Member 2 | `feature/advanced-models-benchmark` | Additional representations and model benchmarking; use the same frozen split and metrics |
| Member 3 | `feature/final-evaluation-bonus` | Final validation comparisons, held-out evaluation after model selection, report, and optional instructor-approved bonus |

All tasks above are planned, not completed. Do not start or report Milestone 2 results in the Milestone 1 notebook. Collaborators should discuss the precise work division and bonus requirements before starting.

## Setup (after publication)

```bash
git clone https://github.com/MaayooMoh/Python-Duplicate-Code-Detector.git
cd Python-Duplicate-Code-Detector
git switch develop
git pull origin develop
```

Follow the README to obtain the exact original archive and install libraries. Each member selects only their assigned branch:

```bash
git switch -c feature/data-baselines-classical-models
# Make and test your actual changes, then stage only the relevant files.
git status
git add <your-changed-files>
git commit -m "feat: describe your actual work"
git push -u origin feature/data-baselines-classical-models
```

Members 2 and 3 replace the branch name with their own. Open a pull request on GitHub with **base: develop** and **compare: your feature branch**; summarize changes, results and tests. Review before merging. Avoid changing frozen input files or sharing credentials, raw sources, model caches or personal information. Only merge a tested, reviewed final integration into main after Milestone 2.

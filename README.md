# dbx-cicd-lab

The practice project for the guide *CI/CD on Databricks*. The labs build it one chapter at a time. This folder shows the **finished** state, so if you get stuck you can compare your files with these.

## What it does

A daily job builds a small summary table from the built-in sample taxi data (`samples.nyctaxi.trips`), then checks the table.

| Step | File | What it does |
|---|---|---|
| 1 | `src/build_summary.py` | Notebook. Writes `daily_trip_summary`, one row per day and fare band. |
| 2 | `src/checks.py` | Notebook. Fails the job if the table looks wrong. |
| Shared logic | `src/transforms.py` | Plain Python rules (`fare_bucket`, `is_valid_trip`). |
| Unit tests | `tests/test_transforms.py` | pytest tests for those rules. |
| Bundle | `databricks.yml`, `resources/daily_summary.job.yml` | Describe the job and the three targets as code. |
| Automation | `.github/workflows/ci.yml`, `deploy-prod.yml`, `teardown.yml` | GitHub Actions: test, deploy, and (manually) tear down. |

## Targets

| Target | Schema | Who deploys it |
|---|---|---|
| `dev` | `workspace.cicd_dev` | You, from the workspace UI |
| `staging` | `workspace.cicd_staging` | GitHub Actions, on every pull request |
| `prod` | `workspace.cicd_prod` | GitHub Actions, after a merge to `main` and an approval |

## Which chapter adds which file

| Chapter | Files |
|---|---|
| 1.2 Git folders | `README.md` (edited) |
| 1.4 What goes in the repo | `.gitignore`, `pyproject.toml`, `src/transforms.py`, `src/build_summary.py` |
| 2.3 Inside databricks.yml | `databricks.yml` (dev target), `resources/daily_summary.job.yml` (build task only) |
| 2.4 Targets | `staging` and `prod` targets in `databricks.yml` |
| 3.2 Unit tests | `tests/test_transforms.py`, `tests/run_tests.py` |
| 3.3 Data tests | `src/checks.py`, `check_summary` task |
| 4.1 GitHub Actions basics | `.github/workflows/ci.yml` (unit tests only) |
| 4.3 Automatic deploys | `deploy-staging` job in `ci.yml`, `.github/workflows/deploy-prod.yml` |
| 4.4 Gates | `timeout_seconds` on the job |
| 5.2 Changing tables safely | an `avg_distance` column (the finished files here do not include it, so you can do the lab) |
| 5.4 Capstone | `.github/workflows/teardown.yml` (and the capstone's duration rule, not included here) |

## Secrets this repo needs (Chapter 4.2)

`DATABRICKS_HOST` and `DATABRICKS_TOKEN` as GitHub repository secrets. **Never** put them in a file.

## How to run

Open this folder in a Databricks workspace as a Git folder.
The labs in "CI/CD on Databricks" add the code step by step.
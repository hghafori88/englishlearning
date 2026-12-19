# Test Report

**Reporting date:** 2026-12-20

## Verified GitHub Actions run

- Workflow run: [Backend CI #18](https://github.com/hghafori88/englishlearning/actions/runs/50553472150)
- Commit tested: `2ea31bd2245d207af7fd6a30754734d23ad5ff0f`
- Environment: GitHub-hosted Ubuntu runner, Python 3.12.16, pytest 8.4.2
- Dependency installation: PASS
- Ruff static analysis: PASS — `All checks passed!`
- Pytest: PASS — 4 passed in 0.38s, no test warnings

## Execution results

| Check | Environment | Result | Notes |
|---|---|---|---|
| Repository metadata and permissions | GitHub connector | PASS | Public repository and push permission confirmed |
| Initial repository contents | GitHub connector | PASS | Empty repository confirmed before initialization |
| Python dependency installation | GitHub Actions | PASS | Project and dev dependencies installed |
| Ruff | GitHub Actions | PASS | `ruff check backend` |
| Backend tests | GitHub Actions | PASS | 4 passed in 0.38 seconds |
| Docker build | Not executed | NOT VERIFIED | Must be run on a Docker-capable runner |
| PostgreSQL integration | Not executed | NOT VERIFIED | Compose stack not started; readiness endpoint behavior is tested with mocked DB outcomes |
| Flutter analysis/tests | Not executed | NOT VERIFIED | Flutter SDK/build runner not configured |
| Web tests/build | Not executed | NOT VERIFIED | Web apps not implemented |
| iOS build | Not executed | NOT VERIFIED | Requires macOS and Xcode |

## Tests included

- `test_liveness_returns_service_metadata`
- `test_root_exposes_health_path`
- `test_readiness_returns_200_when_database_is_available`
- `test_readiness_returns_503_when_database_is_unavailable`

The newer workflow definition upgrades checkout and setup-python actions to v7; that workflow-file change is awaiting a separate CI run.

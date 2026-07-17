# log-report-fixed

Updated:

- `task.toml`
  - Changed artifacts to `["/app/report.json"]`
  - Disabled runtime internet access

- `instruction.md`
  - Rewrote it with three exact, testable JSON requirements

- `environment/Dockerfile`
  - Pinned the Python base image by SHA-256 digest
  - Removed copying the leaked solution hint

- `environment/solution_hint.py`
  - Deleted the leaked reference solution

- `tests/test_outputs.py`
  - Replaced existence-only checks with exact checks for:
    - `total_requests = 6`
    - `unique_ips = 3`
    - `top_path = "/index.html"`

- `tests/test.sh`
  - Added CTRF output at `/app/ctrf.json`
  - Writes `reward.txt` as `1` on pass or `0` on failure

- ZIP bundles
  - Regenerated `environment.zip`, `solution.zip`, and `tests.zip` to match the updated folders.
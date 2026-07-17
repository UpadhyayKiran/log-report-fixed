Analyze the Apache-style access log at `/app/access.log`.

Write a JSON report to `/app/report.json` that satisfies all of these criteria:

1. `total_requests` is the number of non-empty log entries.
2. `unique_ips` is the number of distinct client IP addresses.
3. `top_path` is the request path that occurs most often.

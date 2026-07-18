You are given an Apache-style access log at `/app/access.log`.

Parse the log and write a JSON summary report to `/app/report.json` containing
exactly these three fields:

- `total_requests` (integer): the total number of log lines (requests) in the file.
- `unique_ips` (integer): the number of distinct client IP addresses that appear.
- `top_path` (string): the request path (e.g. `/index.html`) that was requested
  the most times. Ties may be broken arbitrarily.

Example shape of `/app/report.json` (values are illustrative only):

```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
```

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. The object has all three required keys: `total_requests`, `unique_ips`, `top_path`.
3. `total_requests` equals the true number of requests in `/app/access.log`.
4. `unique_ips` equals the true number of distinct client IPs in `/app/access.log`.
5. `top_path` equals the most frequently requested path in `/app/access.log`.

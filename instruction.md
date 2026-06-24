An Apache-style access log is available at /app/access.log.

Generate a JSON report at:

/app/report.json

The JSON must contain exactly these fields:

{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}

Definitions:
- total_requests: total number of log entries.
- unique_ips: number of unique client IP addresses.
- top_path: the most frequently requested path.

Write valid JSON to /app/report.json.

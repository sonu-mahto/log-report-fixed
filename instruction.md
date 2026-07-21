An Apache access log is available at /app/access.log. Write a program that reads the log and creates a JSON report at /app/report.json.

The JSON object must contain exactly these fields:
- total_requests
- unique_ips
- top_path

Success criteria:
1. Write the JSON report to /app/report.json containing total_requests, unique_ips, and top_path.
2. Count the total number of request entries in /app/access.log.
3. Count the number of unique client IP addresses in /app/access.log.
4. Determine the most frequently requested request path in /app/access.log.
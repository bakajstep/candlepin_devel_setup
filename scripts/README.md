# Scripts

Scripts for Candlepin to perform specific actions (e.g., scheduling jobs).

## schedule_jobs.py

CLI helper to schedule Candlepin async jobs via
`/jobs/schedule/{jobKey}` for load or regression testing.

### Usage

Basic auth (defaults match local dev):

```
./schedule_jobs.py InactiveConsumerCleanerJob
```

Schedule a specific count:

```
./schedule_jobs.py InactiveConsumerCleanerJob --count 200
```

Override base URL / credentials:

```
./schedule_jobs.py InactiveConsumerCleanerJob \
  --base-url https://localhost:8443/candlepin \
  --user admin \
  --password admin
```

Use a bearer token instead of basic auth:

```
CP_TOKEN="..." ./schedule_jobs.py InactiveConsumerCleanerJob
```

### Environment variables

- `COUNT` (default `50`)
- `BASE_URL` (default `https://localhost:8443/candlepin`)
- `CP_USER` (default `admin`)
- `CP_PASS` (default `admin`)
- `CP_TOKEN` (optional; overrides basic auth)

### TLS verification

TLS verification is disabled by default. Use `--secure` to enable it.


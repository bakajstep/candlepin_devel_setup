#!/usr/bin/env python3
import argparse
import base64
import os
import ssl
import sys
import urllib.error
import urllib.request


def build_auth_header(username, password, token):
    if token:
        return {"Authorization": f"Bearer {token}"}
    auth = f"{username}:{password}".encode("utf-8")
    encoded = base64.b64encode(auth).decode("ascii")
    return {"Authorization": f"Basic {encoded}"}


def parse_args():
    parser = argparse.ArgumentParser(
        description="Schedule Candlepin async jobs via /jobs/schedule/{jobKey}."
    )
    parser.add_argument(
        "job_key",
        help="Job key to schedule (e.g. InactiveConsumerCleanerJob)",
    )
    parser.add_argument(
        "-n",
        "--count",
        type=int,
        default=int(os.environ.get("COUNT", "50")),
        help="Number of jobs to schedule (default: 50)",
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("BASE_URL", "https://localhost:8443/candlepin"),
        help="Candlepin base URL (default: https://localhost:8443/candlepin)",
    )
    parser.add_argument(
        "--user",
        default=os.environ.get("CP_USER", "admin"),
        help="Basic auth username (default: admin)",
    )
    parser.add_argument(
        "--password",
        default=os.environ.get("CP_PASS", "admin"),
        help="Basic auth password (default: admin)",
    )
    parser.add_argument(
        "--token",
        default=os.environ.get("CP_TOKEN"),
        help="Bearer token (overrides basic auth if set)",
    )
    parser.add_argument(
        "-k",
        "--insecure",
        action="store_true",
        default=True,
        help="Disable TLS verification (default: enabled)",
    )
    parser.add_argument(
        "--secure",
        dest="insecure",
        action="store_false",
        help="Enable TLS verification",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    if args.count < 1:
        print("COUNT must be >= 1")
        sys.exit(1)

    base_url = args.base_url.rstrip("/")
    url = f"{base_url}/jobs/schedule/{args.job_key}"
    headers = build_auth_header(args.user, args.password, args.token)

    context = ssl._create_unverified_context() if args.insecure else None

    for i in range(1, args.count + 1):
        print(f"Scheduling {args.job_key} ({i}/{args.count})")
        req = urllib.request.Request(url, method="POST", headers=headers)
        try:
            with urllib.request.urlopen(req, context=context) as resp:
                status = resp.getcode()
                body = resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            print(f"HTTP {exc.code}")
            if body:
                print(body)
            sys.exit(1)
        except Exception as exc:
            print("Request failed (python error).")
            print(str(exc))
            sys.exit(1)

        if status < 200 or status >= 300:
            print(f"HTTP {status}")
            if body:
                print(body)
            sys.exit(1)

    print("Done.")


if __name__ == "__main__":
    main()


import json
import sys
from collections import Counter
from pathlib import Path

REPORT_FILE = Path("trivy-report.json")


def main():
    print("=" * 50)
    print("SecureFlow AI - Security Gate")
    print("=" * 50)

    try:
        report = json.loads(
            REPORT_FILE.read_text(encoding="utf-8")
        )

        results = report["Results"]

        if not isinstance(results, list) or not results:
            raise ValueError("Missing or empty scan results")

        findings = []

        for result in results:
            vulnerabilities = result.get("Vulnerabilities") or []

            if not isinstance(vulnerabilities, list):
                raise ValueError("Invalid vulnerability data")

            for vuln in vulnerabilities:
                severity = vuln["Severity"]

                if severity not in {
                    "CRITICAL", "HIGH", "MEDIUM", "LOW", "UNKNOWN"
                }:
                    raise ValueError("Invalid severity")

                findings.append(vuln)

    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        print("BLOCKED: Missing or invalid Trivy report.")
        sys.exit(1)

    counts = Counter(
        vuln["Severity"] for vuln in findings
    )

    critical = counts.get("CRITICAL", 0)
    high = counts.get("HIGH", 0)

    print(f"Total findings: {len(findings)}")
    print(f"Critical vulnerabilities: {critical}")
    print(f"High vulnerabilities: {high}")

    if critical > 0:
        print("\nSECURITY GATE: FAILED")
        print("Critical vulnerabilities detected.")
        print("Docker image publishing is blocked.")
        sys.exit(1)

    print("\nSECURITY GATE: PASSED")
    print("No critical vulnerabilities detected.")
    print("Image meets the configured security policy.")
    sys.exit(0)


if __name__ == "__main__":
    main()

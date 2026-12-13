
# SecureFlow AI

### AI-Powered DevSecOps CI/CD Pipeline

![Pipeline](https://github.com/likesh25/secureflow-ai/actions/workflows/devsecops.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED)
![Security](https://img.shields.io/badge/Security-DevSecOps-green)
![AI](https://img.shields.io/badge/AI-Gemini-4285F4)
![Registry](https://img.shields.io/badge/Registry-GHCR-black)

SecureFlow AI is an automated DevSecOps CI/CD pipeline that integrates security scanning, Docker containerization, AI-powered vulnerability analysis, automated security enforcement, and container image publishing.

Every code push triggers a pipeline that scans the source code for exposed secrets, validates the Dockerfile, builds a container image, detects vulnerabilities, and generates a plain-English security report using Google Gemini AI.

Container images are published to GitHub Container Registry only after all mandatory security checks and application tests pass on the main branch.

## Key Results

- Reduced vulnerability findings from 702 to 257.
- Eliminated all 15 detected critical vulnerability findings.
- Achieved a 63.39% reduction in total findings.
- Automatically blocked a vulnerable container release.
- Successfully published the remediated image to GHCR.
- Verified anonymous image downloading and application execution.
- Completed the demonstrated successful pipeline in 56 seconds.

## Architecture

```mermaid
flowchart TD
    A[Developer pushes code] --> B[GitHub Actions]
    B --> C[Gitleaks Secret Scan]
    C --> D[Hadolint Dockerfile Lint]
    D --> E[Docker Image Build]
    E --> F[Trivy Vulnerability Scan]
    F --> G[JSON Vulnerability Report]
    G --> H[Gemini AI Security Analysis]
    H --> I[GitHub Actions Job Summary]
    I --> J{Security Gate}
    J -->|Critical findings detected| K[Block Release]
    J -->|Zero critical findings| L[Run Container]
    L --> M[Health and Application Tests]
    M -->|Tests pass on main| N[GHCR Authentication]
    N --> O[Publish Docker Image]
    O --> P[Public Container Registry]

    classDef blocked fill:#fee2e2,stroke:#dc2626,color:#991b1b
    classDef passed fill:#dcfce7,stroke:#16a34a,color:#166534
    classDef ai fill:#dbeafe,stroke:#2563eb,color:#1e40af

    class K blocked
    class O,P passed
    class H,I ai
```

Any mandatory check failure prevents image publishing.

## Problem Statement

Traditional CI/CD pipelines often focus on building and deploying applications without adequately integrating security validation.

This can result in exposed credentials, insecure Docker configurations, vulnerable dependencies, and unsafe container releases.

Security scanners also produce technical reports that can be difficult for developers to interpret.

SecureFlow AI addresses these problems by integrating automated security checks with AI-generated explanations and deterministic release enforcement.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and automation scripts |
| Flask | Lightweight sample REST API |
| Gunicorn | Application server |
| Docker | Application containerization |
| GitHub Actions | CI/CD automation |
| Gitleaks | Secret detection |
| Hadolint | Dockerfile linting |
| Trivy | Container vulnerability scanning |
| Google Gemini | AI-powered security analysis |
| GHCR | Container image distribution |
| jq | JSON report processing |
| Mermaid | Architecture documentation |

## Pipeline Workflow

### 1. Secret Scanning

Gitleaks scans the Git repository for potentially exposed credentials, API keys, tokens, and other secrets.

Detected secrets cause the pipeline to fail. Secret values are redacted from scanner output.

### 2. Dockerfile Linting

Hadolint validates the Dockerfile against container development best practices.

Dockerfile violations that produce a non-zero exit status block further execution.

### 3. Docker Image Build

Docker builds the application image and tags it with the current Git commit SHA.

The application runs using a non-root user with UID and GID 10001.

### 4. Vulnerability Scanning

Trivy scans the built container image for known vulnerabilities in operating system packages and application dependencies.

Findings are exported to `trivy-report.json` and classified by severity:

- CRITICAL
- HIGH
- MEDIUM
- LOW
- UNKNOWN

### 5. AI Security Reporting

The Python reporting script processes vulnerability findings and uses Google Gemini to generate a human-readable security analysis.

The report explains security risks, affected packages, recommended remediation steps, and release readiness.

The report is displayed in the GitHub Actions job summary.

Gemini is advisory only. It does not control the release decision.

### 6. Automated Security Gate

A deterministic Python script evaluates the Trivy JSON report.

The pipeline fails when critical vulnerabilities are detected or when the report is missing or invalid.

The configured policy requires zero critical vulnerability findings.

### 7. Application Testing

After the security gate passes, the pipeline starts the container and verifies:

- Application availability
- Container startup readiness
- Health endpoint
- Application endpoint

### 8. Container Image Publishing

After all mandatory checks pass, eligible main-branch runs authenticate to GitHub Container Registry using the GitHub-provided token.

The scanned and tested image is published with two tags:

- `latest`
- Full Git commit SHA

Pull request runs do not publish container images.

## Security Policy

| Condition | Pipeline Decision |
|---|---|
| Secrets detected | Block |
| Dockerfile lint failure | Block |
| Docker build failure | Block |
| Vulnerability scanner failure | Block |
| Missing or invalid vulnerability report | Block |
| Critical vulnerability findings | Block |
| High vulnerability findings | Report |
| Medium, low, or unknown findings | Report |
| Application test failure | Block |
| All mandatory checks pass on an eligible main run | Publish |

The security gate is independent of AI-generated recommendations.

## Vulnerability Remediation Demonstration

The initial container used an outdated Python 3.9.18 Debian Bookworm base image.

Trivy detected 702 vulnerability findings, including 15 critical and 164 high-severity findings.

The security gate rejected the image and skipped GHCR authentication and publishing.

The base image was then upgraded to Python 3.13.18 with Debian Trixie without weakening the security policy.

### Before vs. After

| Severity | Before | After | Reduction |
|---|---:|---:|---:|
| Critical | 15 | 0 | 100% |
| High | 164 | 61 | 62.80% |
| Medium | 291 | 89 | 69.42% |
| Low | 208 | 91 | 56.25% |
| Unknown | 24 | 16 | 33.33% |
| Total | 702 | 257 | 63.39% |

| Release Result | Before | After |
|---|---|---|
| Security gate | Failed | Passed |
| Container publishing | Blocked | Successful |
| GitHub Actions run | #11 | #12 |
| Workflow duration | 37 seconds | 56 seconds |

The demonstrated scan reduced total findings by 445 and eliminated all detected critical findings.

These results represent the recorded scans and may change as vulnerability databases are updated.


## Demonstration Screenshots

### 1. Vulnerable Pipeline — Release Blocked

The pipeline detects critical vulnerabilities and prevents the Docker image from being published.

![Vulnerable Pipeline](screenshots/01-vulnerable-pipeline.png)

### 2. Security Gate — Failed

The initial image contained 702 vulnerability findings, including 15 critical and 164 high-severity findings.

![Security Gate Blocked](screenshots/02-security-gate-blocked.png)

### 3. AI Security Report — Before Remediation

Gemini AI explains the detected vulnerabilities, affected packages, security risks, and recommended remediation steps.

![AI Security Report Before](screenshots/03-ai-security-report-before.png)

### 4. Successful Pipeline — After Remediation

After upgrading the Python base image, the pipeline passes all mandatory checks and publishes the Docker image to GHCR.

![Successful Pipeline](screenshots/04-secure-pipeline.png)

### 5. Security Gate — Passed

The updated image contains zero critical vulnerability findings and satisfies the configured release policy.

![Security Gate Passed](screenshots/05-security-gate-passed.png)

### 6. AI Security Report — After Remediation

Total vulnerability findings decreased from 702 to 257, representing a 63.39% reduction.

The AI report continues to highlight the remaining 61 high-severity findings and recommends further remediation before production deployment.

![AI Security Report After](screenshots/06-ai-security-report-after.png)

### 7. Published Docker Image

The successfully scanned and tested container image is published to the public GitHub Container Registry.

![GHCR Published Image](screenshots/07-ghcr-published-image.png)

### 8. Public Container Image Verification

The published image was downloaded without authentication, executed locally, and verified using the application and health endpoints.

![Public Image Test](screenshots/08-public-image-test.png)

## Repository Structure

```text
secureflow-ai/
├── .github/
│   └── workflows/
│       └── devsecops.yml
├── app/
│   └── app.py
├── scripts/
│   ├── ai_report.py
│   └── security_gate.py
├── screenshots/
├── .dockerignore
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Run the Published Application

The container image is publicly available on GitHub Container Registry.

### Pull the image

```bash
docker pull ghcr.io/likesh25/secureflow-ai:latest
```

### Start the container

```bash
docker run -d \
  --name secureflow-ai \
  -p 127.0.0.1:8080:8000 \
  ghcr.io/likesh25/secureflow-ai:latest
```

### Test the application

```bash
curl http://localhost:8080/
```

Expected response:

```json
{
  "message": "DevSecOps Pipeline is running!",
  "project": "SecureFlow AI",
  "status": "success"
}
```

### Test the health endpoint

```bash
curl http://localhost:8080/health
```

Expected response:

```json
{
  "status": "healthy"
}
```

### Stop and remove the container

```bash
docker rm -f secureflow-ai
```

## Build Locally

```bash
git clone https://github.com/likesh25/secureflow-ai.git

cd secureflow-ai

docker build -t secureflow-ai:local .

docker run --rm \
  -p 127.0.0.1:8080:8000 \
  secureflow-ai:local
```

## Configure the CI/CD Pipeline

To configure AI reporting in your own copy of the repository:

1. Obtain a Gemini API key from Google AI Studio.
2. Open the GitHub repository settings.
3. Navigate to Secrets and variables > Actions.
4. Create a repository secret named `GEMINI_API_KEY`.
5. Push code or manually trigger the workflow.

The pipeline uses the GitHub-provided `GITHUB_TOKEN` for GHCR authentication.

AI reporting credentials are supplied only to eligible main-branch runs and are not exposed to pull request runs.

## Supply-Chain Security

The project incorporates the following security measures:

- GitHub Checkout pinned to a full commit SHA.
- Gitleaks container image pinned to a SHA-256 digest.
- Hadolint container image pinned to a SHA-256 digest.
- Trivy container image pinned to a SHA-256 digest.
- Trivy executed directly as a container instead of using its GitHub Action.
- Git checkout credential persistence disabled.
- Non-root application container execution.
- Secret values redacted during Gitleaks scanning.
- API credentials stored using GitHub Actions secrets.
- Container publishing restricted to eligible main-branch runs.
- Security enforcement independent of AI output.
- The same locally built image is scanned, tested, and published.

Immutable references reduce the risk of unexpected changes to version tags. They do not eliminate all supply-chain risks.

## Cost

The project is designed to operate at zero monetary cost using public repositories, open-source security tools, and available free service tiers.

| Service | Intended Cost |
|---|---:|
| Public GitHub repository | Free |
| Standard GitHub-hosted runners for public repositories | Free |
| Docker | Free for eligible personal use |
| Gitleaks | Free |
| Hadolint | Free |
| Trivy | Free |
| Gemini API free tier | Free within applicable limits |
| Public GHCR container images | Free |
| Target total | ₹0 |

Service pricing, quotas, and free-tier availability may change.

## Security Limitations

This project is an educational DevSecOps implementation, not a guarantee of production security.

- The remediated image still contains 61 high-severity findings.
- The configured policy blocks critical findings, not all vulnerabilities.
- The Python base image uses a version tag rather than an immutable digest.
- Transitive Python dependencies are not fully locked.
- The build job has package write permissions.
- AI-generated recommendations may contain inaccuracies.
- Vulnerability findings depend on scanner coverage and database freshness.
- Gemini free-tier data may be used to improve Google's products. Private or sensitive information must not be submitted.

## Future Improvements

- Software Bill of Materials (SBOM) generation
- Container image signing with Cosign
- Automated dependency updates
- Infrastructure-as-code security scanning
- Digest-pinned application base image
- Separate least-privilege publishing job
- Scheduled vulnerability rescanning
- Stricter severity-based release policies

These are potential future enhancements and are not part of the current implementation.

## Author

**Likesh Patle**

Artificial Intelligence and Data Science Engineering

GitHub: https://github.com/likesh25

## Project Links

- Source Code: https://github.com/likesh25/secureflow-ai
- CI/CD Pipeline: https://github.com/likesh25/secureflow-ai/actions
- Container Registry: https://github.com/likesh25?tab=packages

---

SecureFlow AI demonstrates how automated security scanning, AI-assisted vulnerability analysis, and deterministic release policies can be integrated into a modern CI/CD pipeline.

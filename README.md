# SecureFlow AI

An AI-powered DevSecOps CI/CD pipeline for automated
container security scanning and vulnerability reporting.

## Features

- Automated Docker image builds
- Secret detection using Gitleaks
- Dockerfile linting using Hadolint
- Vulnerability scanning using Trivy
- AI-powered security reports using Gemini
- Security gates before image publishing
- GitHub Container Registry integration

## Project Status

Under active development.

The initial Docker image intentionally uses an outdated
base image for security testing. Do not use it in production.

## Technology Stack

Python, Flask, Gunicorn, Docker, GitHub Actions,
Gitleaks, Hadolint, Trivy, Gemini API and GHCR.

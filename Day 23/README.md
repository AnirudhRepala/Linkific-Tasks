# CI/CD Setup for QA Testing

## Overview
This document explains the basic CI/CD workflow configured for QA testing using GitHub Actions.

## Objective
To understand how a CI/CD pipeline can automatically trigger a workflow when code changes are pushed to GitHub or when a pull request is created.

## Tools Used
- GitHub Actions
- Python 3.12
- Pytest
- Selenium
- Requests

## Workflow Configuration
**Workflow file:** `.github/workflows/qa-tests.yml`

The workflow is configured to run on:
- Push events to the `main` branch.
- Pull requests targeting the `main` branch.

## Pipeline Steps
1. Checkout the repository.
2. Set up Python 3.12.
3. Upgrade pip.
4. Install required Python packages: Pytest, Selenium and Requests.
5. Execute the configured workflow command.

## Execution and Verification
The workflow was triggered after the workflow file was pushed to GitHub. The execution completed successfully and GitHub Actions displayed a green success status.

**Note:** The current workflow verifies the CI setup and dependency installation. Its final command is a demonstration message.

## Benefits of CI/CD for QA
- Automates workflow execution after code changes.
- Helps identify configuration and dependency issues.
- Provides visibility into workflow success or failure.
- Supports faster feedback during development.

## Conclusion
A basic CI workflow was configured using GitHub Actions and successfully executed. This provides an introduction to integrating automated QA checks into a CI/CD pipeline.

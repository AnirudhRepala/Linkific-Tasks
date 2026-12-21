# Day 16 – Security Testing

## Overview

This covers the fundamentals of software security testing, common web application vulnerabilities, security test case design and vulnerability scanning using OWASP ZAP

## Objectives

- Understand security testing fundamentals
- Study the OWASP Top 10 vulnerabilities
- Prepare security test cases
- Perform a security scan using OWASP ZAP
- Document security findings and create a security testing checklist

## Security Testing Basics

Security testing verifies that an application protects its data and resources against unauthorized access, misuse, and common security threats

Key areas include:

- Authentication
- Authorization
- Input validation
- Session management
- Data protection
- Security configuration

## OWASP Top 10

The OWASP Top 10 (2021) identifies major web application security risk categories:

1. Broken Access Control
2. Cryptographic Failures
3. Injection
4. Insecure Design
5. Security Misconfiguration
6. Vulnerable and Outdated Components
7. Identification and Authentication Failures
8. Software and Data Integrity Failures
9. Security Logging and Monitoring Failures
10. Server-Side Request Forgery (SSRF)

## Security Test Cases

Prepared 35 security test cases covering:

- Authentication and login
- Access control
- SQL injection and XSS
- Input validation
- Session management
- Data protection
- File upload security
- HTTP security configuration

## OWASP ZAP Security Scan

- **Tool:** OWASP ZAP 2.17.1
- **Target:** OWASP Juice Shop demo application
- **Scan approach:** Passive security assessment

### Scan Summary

| Risk Level    | Alert Types |
| ------------- | ----------: |
| High          |           0 |
| Medium        |           4 |
| Low           |           4 |
| Informational |           3 |
| **Total**     |      **11** |

The scan identified potential security weaknesses involving HTTP security headers, session handling, and information disclosure.

The detailed scan report was generated and saved as `Day16_ZAP_Security_Report.html`.

## Security Testing Checklist

A security checklist was prepared covering:

- Authentication
- Authorisation and access control
- Input validation
- Session management
- Data protection
- Security configuration
- File upload security
- Security scanning

## Tools Used

- OWASP ZAP
- Google Docs

## Project Deliverables

1. OWASP Top 10 Understanding Document
2. Security Test Cases (35 test cases)
3. OWASP ZAP Security Scan Report
4. Security Testing Checklist
5. README Documentation

## Conclusion

This activity provided practical exposure to security testing fundamentals, security test case preparation and passive vulnerability scanning using OWASP ZAP. The findings were documented for review and further security assessment

# Day 8 – Bug Reporting and Bug Life Cycle

## Overview

This project focuses on understanding the Bug Life Cycle, writing effective bug reports, classifying defects based on severity and priority and following bug reporting best practices.

The objective is to understand how QA engineers identify, document, track and communicate software defects during the software testing process.

## Bug Life Cycle

The Bug Life Cycle describes the different stages a defect goes through from identification until closure.

### Bug Life Cycle Stages

- **New:** A tester identifies and reports a defect.
- **Assigned:** The defect is assigned to a developer.
- **Open:** The developer starts investigating the issue.
- **Fixed:** The developer implements a fix.
- **Retest:** The tester tests the application again.
- **Verified:** The tester confirms that the defect has been fixed.
- **Closed:** The defect is officially closed.
- **Reopened:** The defect still exists after the fix.
- **Rejected:** The reported issue is not accepted as a valid defect.
- **Deferred:** The defect is accepted but its resolution is postponed.

## Bug Report Template

A bug report should contain sufficient information for developers to understand and reproduce the issue.

The following fields are included in the bug report tracker:

- Bug ID
- Summary
- Description
- Preconditions
- Steps to Reproduce
- Expected Result
- Actual Result
- Severity
- Priority
- Status
- Environment
- Evidence / Screenshot Link
- Reporter
- Date Reported
- Validation / Notes

Each report should describe one distinct defect.

## Practice Bug Reports

A total of 20 realistic practice scenarios were prepared using common application functionalities.

The scenarios cover:

- Login and authentication.
- Search functionality.
- Product details.
- Shopping cart.
- Checkout validation.
- Registration forms.
- Form validation.
- Navigation.
- Sorting.

## Severity vs. Priority

### Severity

Severity describes the impact of a defect on application functionality.

Severity levels:

- Critical
- Major
- Minor
- Trivial

### Priority

Priority describes how urgently a defect should be fixed.

Priority levels:

- P1 – High
- P2 – Medium
- P3 – Low

Severity and priority are related but not identical. A defect with low severity may still have high priority because of business requirements.

## Bug Reporting Best Practices

The following practices help create effective bug reports:

1. Write clear and meaningful bug summaries.
2. Provide accurate reproduction steps.
3. Mention expected and actual results separately.
4. Assign appropriate severity and priority.
5. Include environment details.
6. Attach screenshots or recordings whenever possible.
7. Report one distinct issue at a time.
8. Check for duplicate bug reports.
9. Use professional and objective language.
10. Keep defect status updated throughout the bug life cycle.

## Tools Used

- Google Sheets, Google Docs – Bug report preparation and tracking.
- Git and GitHub – Version control and documentation.
- Demo applications – Practical defect verification and learning.

## 8. Conclusion

Through this assignment, I learned how defects move through the Bug Life Cycle and how to prepare structured bug reports.

I also understood the difference between severity and priority and learned best practices for communicating defects effectively.

This exercise provided a practical understanding of how QA engineers document, classify and track defects during software testing.

# Day 9 – Jira Bug Tracking and Project Management

## Overview

This project demonstrates the use of Jira for managing software testing activities, tracking bugs, organizing work items and monitoring project progress.

A Scrum project named **QA Testing Project** was created to practice Jira's issue management, board configuration, dashboard creation and JQL filtering features.

## Jira Project Setup

- Project Name: QA Testing Project
- Project Type: Scrum
- Project Key: SCRUM
- Issue Type: Bug
- Workflow Statuses:
  - To Do
  - In Progress
  - In Review
  - Done

## Jira Issue Types

1. **Bug:** Used to report defects or unexpected behavior found during software testing.
2. **Story:** Represents a user requirement or feature, usually written from the user's perspective.
3. **Task:** Used to track general work or activities that need to be completed.
4. **Sub-task:** A smaller piece of work created under a parent issue, such as a Story, Task or Bug.

These issue types help organize development and testing work and make project tracking easier

## Bug Reporting and Tracking

Created 20 simulated bug reports in Jira to practice bug logging and tracking.

Each bug report includes:
- Bug Summary
- Description
- Environment
- Preconditions
- Steps to Reproduce
- Expected Result
- Actual Result
- Severity
- Priority

## Scrum Board Configuration

Configured a Scrum board to organize work items across the following workflow stages:

- To Do
- In Progress
- In Review
- Done

The board provides a visual view of work item status and supports sprint and backlog management.

## Dashboard Configuration

Created a custom dashboard named **QA Testing Dashboard**.

Configured the following gadgets:

- **Pie Chart:** Displays work items grouped by status.
- **Filter Results:** Displays bug issues from the saved QA Project - All Bugs filter.
- **Average Age Chart:** Displays the average number of days unresolved issues remain open.

These gadgets provide a visual overview of project work items and their status

## JQL Queries and Saved Filters

Practiced Jira Query Language (JQL) to search and filter bug issues.

### Query 1: All Bugs

`project = SCRUM AND issuetype = Bug ORDER BY created DESC`

Displays all bug issues in the project.

### Query 2: Unresolved Bugs

`project = SCRUM AND issuetype = Bug AND status != Done ORDER BY priority DESC`

Displays bugs that have not reached Done status.

### Query 3: High-Priority Bugs

`project = SCRUM AND issuetype = Bug AND priority = High ORDER BY created DESC`

Displays bugs with High priority. No matching issues were returned because the current practice issues have Medium priority.

### Query 4: Bugs Reported by Me

`project = SCRUM AND issuetype = Bug AND reporter = currentUser() ORDER BY created DESC`

Displays bugs reported by the currently logged-in user.

### Query 5: Bugs in To Do

`project = SCRUM AND issuetype = Bug AND status = "To Do" ORDER BY created DESC`

Displays bugs currently in the To Do status.

### Query 6: Unassigned Bugs

`project = SCRUM AND issuetype = Bug AND assignee IS EMPTY ORDER BY created DESC`

Displays bugs that have not been assigned to a user.

Saved filters were created to reuse these queries.

## Key Learnings

- Creating and configuring a Jira Scrum project.
- Understanding issue types and workflows.
- Creating and managing bug reports.
- Using a Scrum board to organize work.
- Understanding backlog and sprint concepts.
- Creating custom dashboards and gadgets.
- Writing JQL queries to filter work items.
- Saving and reusing filters.
- Monitoring bugs through dashboard reports.

## Conclusion

This exercise provided practical experience with Jira's bug tracking, Scrum board, dashboard and JQL capabilities. It demonstrated how Jira can be used to organize testing activities, track issues and monitor project progress.

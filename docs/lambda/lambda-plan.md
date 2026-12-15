
# Event-Driven Lambda Plan – WorkLog

**Team:** Team1  
**Project:** WorkLog – Enterprise Employee Time Tracking System  
**Date:** 15 December 2026  
**Implementation Status:** Proposed AWS architecture and local Python prototype


## 1. Project Overview

WorkLog is a cloud-native employee time tracking system inspired by Clockify. It allows employees to record working hours, manage assigned tasks, and view daily and weekly timesheets.

Managers can monitor employee productivity, assign tasks, and generate reports. Administrators can configure working-hour policies and manage system settings.

The system uses event-driven architecture to automate background operations such as working-hour validation, notifications, timesheet calculations, and report generation.


## 2. Events in Our Application

The following events have been identified based on the functional requirements of WorkLog.

| Event Name | When It Happens | Event Source | Lambda Responsibility |
|---|---|---|---|
| TimeEntrySubmitted | An employee stops a timer or saves a manual time entry | Backend application | Recalculate timesheet totals |
| DailyHoursCheckRequested | Scheduled daily check at 17:15 | Amazon EventBridge Scheduler | Validate daily working hours |
| WeeklyTargetCheckRequested | End of the configured working week | Amazon EventBridge Scheduler | Validate weekly working-hour targets |
| TaskAssigned | A manager assigns a task to an employee | Backend application | Generate employee notification |
| ReportRequested | A manager requests a report export | Amazon SQS | Generate a report and store it in Amazon S3 |

A daily incomplete timesheet is an outcome of the compliance check rather than the scheduled triggering event.

Additional events may be introduced as the application develops.


## 3. Chosen First Lambda Function

**Function Name:** CheckDailyHoursCompliance

**Function Directory:** `lambda/check-daily-hours/`

**Source File:** `lambda/check-daily-hours/lambda_function.py`

**Language:** Python 3

**Handler:** `lambda_function.lambda_handler`

### 3.1 Purpose

The purpose of this Lambda function is to automatically determine whether employees have completed their required daily working hours.

Under the initial WorkLog working-hour policy, employees are expected to complete at least eight hours per scheduled working day.

Employees who have not completed the required working hours will receive a reminder.

### 3.2 Why We Chose This Function

We selected this function because daily working-hour compliance is one of the core business requirements of WorkLog.

Benefits include:

- Automatically checking employee working hours.
- Reducing manual work for managers.
- Identifying employees with incomplete timesheets.
- Checking employees who have not submitted any time entries.
- Supporting configurable working-hour policies.
- Reducing unnecessary continuous background processing.
- Supporting scalable cloud-native architecture.


## 4. Event Trigger

### 4.1 Primary Trigger

The primary trigger is Amazon EventBridge Scheduler.

The scheduler will invoke the Lambda function every day at 17:15 Cambodia time.

| Configuration | Value |
|---|---|
| Event Source | Amazon EventBridge Scheduler |
| Event Type | Scheduled event |
| Schedule Expression | `cron(15 17 * * ? *)` |
| Time Zone | Asia/Phnom_Penh |
| Execution Time | 17:15 |
| Flexible Time Window | Off |
| Target | CheckDailyHoursCompliance |

The function will only evaluate active employees who are scheduled to work on the selected date.

The scheduled time is a proposed daily checkpoint. Employees may still submit additional time entries after the check.

### 4.2 Future Trigger

A future version may support additional triggering events when:

- An employee submits a time entry.
- An employee updates a time entry.
- An employee deletes a time entry.

These events can be published by the backend application to update timesheet totals.


## 5. Proposed AWS Architecture

![WorkLog Daily Hours AWS Architecture](images/daily-hours-architecture.png)

### AWS Services

| AWS Service | Responsibility |
|---|---|
| Amazon EventBridge Scheduler | Automatically trigger the Lambda function |
| AWS Lambda | Process daily working-hour compliance |
| Amazon DynamoDB | Store employee schedules, working-hour policies, time records and compliance results |
| Amazon SNS | Publish employee reminder notifications |
| Amazon SQS | Handle failed event deliveries through a dead-letter queue |
| Amazon CloudWatch | Store logs and monitor function execution |
| AWS IAM | Control access permissions between AWS services |

### Architecture Description

1. EventBridge Scheduler triggers the Lambda function at the configured time.
2. Lambda retrieves the employee records and working-hour policies from DynamoDB.
3. Lambda calculates the total working minutes for each eligible employee.
4. Lambda compares the total with the required daily target.
5. Compliance results are stored in DynamoDB.
6. Incomplete employees are identified and notification records are created.
7. Amazon SNS publishes reminder notifications.
8. Amazon CloudWatch records execution logs and monitoring information.

The application can display in-app notifications using notification records stored in the database.

The database and messaging integrations described above are proposed production components and are not yet connected to the local prototype.


## 6. Input, Process and Output

### 6.1 Input

The production Lambda function will receive a scheduled event containing the scheduled timestamp.

It will determine the local working date and retrieve the required employee data.

For local testing, the prototype receives employee data directly through a JSON event.

The input contains:

| Field | Data Type | Description |
|---|---|---|
| date | String | Date to check |
| employees | Array | Employee records |
| employee_id | String | Unique employee identifier |
| active | Boolean | Employee account status |
| scheduled_to_work | Boolean | Whether the employee is expected to work |
| required_minutes | Integer | Required daily working minutes |
| time_entries_minutes | Array | Recorded working durations |

Example input:

```json
{
  "date": "2026-12-15",
  "employees": [
    {
      "employee_id": "EMP001",
      "active": true,
      "scheduled_to_work": true,
      "required_minutes": 480,
      "time_entries_minutes": [120, 270]
    }
  ]
}
```

### 6.2 Processing Logic

The function performs the following operations:

1. Validate the input date.
2. Retrieve the employee records from the input.
3. Check whether each employee is active.
4. Check whether the employee is scheduled to work.
5. Retrieve the employee's required daily working minutes.
6. Calculate total working minutes.
7. Compare worked minutes with required minutes.
8. Calculate remaining working minutes.
9. Determine the compliance status.
10. Prepare a notification if the daily target is not met.
11. Return the compliance results.

### Working-Hour Calculation

The initial daily working-hour target is eight hours.

Required Minutes = 8 × 60 = 480 minutes

Worked Minutes = Sum of all valid time-entry durations

Remaining Minutes = Maximum of (0, Required Minutes - Worked Minutes)

For example:

- First time entry: 120 minutes
- Second time entry: 270 minutes
- Total working time: 390 minutes
- Required working time: 480 minutes
- Remaining working time: 90 minutes

Therefore, the employee has not completed the daily target.

### 6.3 Compliance Rules

| Condition | Status | Action |
|---|---|---|
| Worked minutes >= Required minutes | COMPLIANT | Record successful compliance |
| Worked minutes < Required minutes | INCOMPLETE | Prepare reminder notification |
| Employee is inactive | SKIPPED | Do not evaluate employee |
| Employee is not scheduled to work | SKIPPED | Do not evaluate employee |

Working-hour targets are configurable instead of permanently hardcoded into the Lambda function.

### 6.4 Output

The Lambda function returns:

- Working date.
- Number of employees checked.
- Number of incomplete employees.
- Individual compliance results.
- Remaining working minutes.
- Prepared notification messages.

Example result:

```json
{
  "employee_id": "EMP001",
  "date": "2026-12-15",
  "worked_minutes": 390,
  "required_minutes": 480,
  "remaining_minutes": 90,
  "status": "INCOMPLETE"
}
```


## 7. Lambda Function Workflow

![Daily Hours Compliance Workflow](images/daily-hours-workflow.png)

### Workflow Description

1. Start the Lambda function.
2. Receive and validate the event.
3. Retrieve employee data.
4. Check employee eligibility.
5. Skip inactive employees and non-working days.
6. Calculate total working minutes.
7. Compare the total with the required target.
8. Record compliance when the target is met.
9. Prepare a notification when the target is not met.
10. Continue processing the remaining employees.
11. Return the final compliance summary.
12. End function execution.


## 8. Error Handling and Reliability

The function must handle the following situations:

| Situation | Handling |
|---|---|
| Missing required input | Reject the invalid event |
| Invalid date | Raise a validation error |
| Negative working duration | Reject the invalid duration |
| Duplicate employee ID | Reject the duplicated record |
| Employee has no time entries | Calculate zero working minutes |
| Inactive employee | Skip the employee |
| Non-working day | Skip the employee |
| Database connection failure | Log the error and allow retry in production |
| Notification delivery failure | Use retry and failure-handling mechanisms in production |

### Idempotency

AWS Lambda may process an event more than once.

To reduce duplicate notifications, the system uses a deterministic notification identifier based on the employee ID and working date.

Example:

`daily:2026-12-15:EMP001`

The future production implementation will use conditional database writes and a durable notification outbox to prevent duplicate notification records.

### Security

- Apply least-privilege AWS IAM permissions.
- Do not hardcode AWS credentials.
- Restrict access to employee information.
- Avoid logging sensitive employee data.
- Store sensitive configuration securely.

### Scalability

For large organizations, the function should process employee records using pagination and bounded batches.

Amazon SQS may be used to distribute larger workloads across multiple Lambda invocations.


## 9. Testing

### 9.1 Test Cases

| Test ID | Scenario | Worked Minutes | Expected Result | Remaining Minutes |
|---|---|---:|---|---:|
| TC01 | Employee works 6.5 hours | 390 | INCOMPLETE | 90 |
| TC02 | Employee works exactly 8 hours | 480 | COMPLIANT | 0 |
| TC03 | Employee works 9 hours | 540 | COMPLIANT | 0 |
| TC04 | Employee submits no time entries | 0 | INCOMPLETE | 480 |
| TC05 | Employee has a non-working day | 0 | SKIPPED | N/A |
| TC06 | Employee is inactive | 0 | SKIPPED | N/A |
| TC07 | Negative working duration | -60 | Validation error | N/A |
| TC08 | Repeated identical event | N/A | Consistent output and notification IDs | N/A |

### 9.2 Test Files

- Lambda implementation: [lambda_function.py](../../lambda/check-daily-hours/lambda_function.py)
- Test event: [test_event.json](../../lambda/check-daily-hours/test_event.json)
- Expected output: [expected_output.json](../../lambda/check-daily-hours/expected_output.json)

### 9.3 Expected Test Summary

| Result | Total |
|---|---:|
| Employees provided | 6 |
| Employees checked | 4 |
| Compliant employees | 2 |
| Incomplete employees | 2 |
| Skipped employees | 2 |
| Notifications prepared | 2 |

### 9.4 Testing Evidence

A screenshot of the local test execution will be added after successful testing.

![Lambda test result](images/lambda-test-result.png)

## 10. Repository Structure

```text
WorkLog/
├── README.md
├── .gitignore
├── docs/
│   └── lambda/
│       ├── lambda-plan.md
│       └── images/
│           ├── daily-hours-architecture.png
│           ├── daily-hours-workflow.png
│           └── lambda-test-result.png
└── lambda/
    └── check-daily-hours/
        ├── lambda_function.py
        ├── test_event.json
        └── expected_output.json
```


## 11. Implementation Status

### Current Prototype

- Daily working-hour calculation.
- Configurable working-hour targets.
- Employee eligibility checking.
- Compliance status generation.
- Remaining working-minute calculation.
- Notification message preparation.
- JSON input and output.
- Local testing support.

### Future Implementation

- Amazon EventBridge Scheduler integration.
- Amazon DynamoDB integration.
- Compliance result persistence.
- Amazon SNS notification delivery.
- Durable notification deduplication.
- Amazon CloudWatch monitoring.
- AWS IAM configuration.
- AWS deployment and integration testing.


## 12. Conclusion

The CheckDailyHoursCompliance Lambda function demonstrates how event-driven architecture can automate an important business process in WorkLog.

By using Amazon EventBridge Scheduler and AWS Lambda, the proposed system can automatically evaluate employee working-hour compliance without requiring a continuously running background process.

This approach supports automation, scalability, maintainability, and efficient cloud resource utilization.

The current implementation provides a locally testable business-logic prototype that will serve as the foundation for future AWS integration.

All completed work will be submitted through a reviewed pull request into the develop branch.

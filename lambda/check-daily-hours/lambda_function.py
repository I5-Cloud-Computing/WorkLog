
import json
from datetime import date


def lambda_handler(event, context):
    """
    WorkLog - CheckDailyHoursCompliance

    Evaluate employee daily working-hour compliance
    using a supplied employee data snapshot.

    AWS database and notification integration will
    be implemented in the production version.
    """

    # 1. Validate and retrieve the working date
    check_date = date.fromisoformat(
        event["date"]
    ).isoformat()

    # 2. Retrieve employees from the event
    employees = event["employees"]

    results = []
    notifications = []
    seen_employees = set()

    # 3. Process each employee
    for employee in employees:

        employee_id = employee["employee_id"]

        # Prevent duplicate employee processing
        if employee_id in seen_employees:
            raise ValueError(
                "Duplicate employee ID"
            )

        seen_employees.add(employee_id)

        # Skip inactive employees
        if not employee["active"]:
            continue

        # Skip employees not scheduled to work
        if not employee["scheduled_to_work"]:
            continue

        # 4. Retrieve required working minutes
        required_minutes = employee["required_minutes"]

        if (
            type(required_minutes) is not int
            or required_minutes <= 0
        ):
            raise ValueError(
                "Required minutes must be a positive integer"
            )

        # 5. Retrieve time entries
        time_entries = employee["time_entries_minutes"]

        # Validate working durations
        for duration in time_entries:
            if type(duration) is not int or duration < 0:
                raise ValueError(
                    "Entry durations must be non-negative integers"
                )

        # 6. Calculate total working minutes
        worked_minutes = sum(time_entries)

        # 7. Calculate remaining minutes
        remaining_minutes = max(
            0,
            required_minutes - worked_minutes
        )

        # 8. Determine compliance status
        if worked_minutes >= required_minutes:
            status = "COMPLIANT"
        else:
            status = "INCOMPLETE"

        # 9. Create compliance result
        result = {
            "employee_id": employee_id,
            "date": check_date,
            "worked_minutes": worked_minutes,
            "required_minutes": required_minutes,
            "remaining_minutes": remaining_minutes,
            "status": status
        }

        results.append(result)

        # 10. Prepare reminder notification
        if status == "INCOMPLETE":

            notification = {
                "notification_id": (
                    f"daily:{check_date}:{employee_id}"
                ),
                "employee_id": employee_id,
                "message": (
                    f"You need {remaining_minutes} more "
                    f"minutes to meet today's target."
                )
            }

            notifications.append(notification)

    # 11. Create final response
    output = {
        "date": check_date,
        "checked": len(results),
        "incomplete": len(notifications),
        "results": results,
        "notifications": notifications
    }

    # 12. Log execution summary
    print(json.dumps({
        "date": check_date,
        "checked": len(results),
        "incomplete": len(notifications)
    }))

    # 13. Return compliance summary
    return output


# Local testing
if __name__ == "__main__":

    from pathlib import Path

    event_path = Path(__file__).with_name(
        "test_event.json"
    )

    with event_path.open("r", encoding="utf-8") as file:
        test_event = json.load(file)

    response = lambda_handler(test_event, None)

    print("\n========== WORKLOG LAMBDA RESULT ==========\n")

    print(json.dumps(response, indent=4))

    print("\n===========================================\n")

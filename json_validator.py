
import json

INPUT_FILE = "employees.json"
OUTPUT_FILE = "validation_report.json"

REQUIRED_FIELDS = {"id", "name", "age", "salary"}


def validate_employee(employee, index, seen_ids):
    errors = []

    if not isinstance(employee, dict):
        return [f"Record {index}: Expected a JSON object."]

    missing = REQUIRED_FIELDS - employee.keys()

    if missing:
        errors.append(
            f"Record {index}: Missing fields: {', '.join(sorted(missing))}"
        )

    if "id" in employee:
        emp_id = employee["id"]

        if not isinstance(emp_id, int) or isinstance(emp_id, bool):
            errors.append(f"Record {index}: ID must be an integer.")
        elif emp_id in seen_ids:
            errors.append(f"Record {index}: Duplicate ID {emp_id}.")
        else:
            seen_ids.add(emp_id)

    if "name" in employee:
        if not isinstance(employee["name"], str) or not employee["name"].strip():
            errors.append(f"Record {index}: Name must be a non-empty string.")

    if "age" in employee:
        age = employee["age"]

        if not isinstance(age, int) or isinstance(age, bool):
            errors.append(f"Record {index}: Age must be an integer.")
        elif not 18 <= age <= 100:
            errors.append(f"Record {index}: Age must be between 18 and 100.")

    if "salary" in employee:
        salary = employee["salary"]

        if (not isinstance(salary, (int, float))
                or isinstance(salary, bool)):
            errors.append(f"Record {index}: Salary must be numeric.")
        elif salary < 0:
            errors.append(f"Record {index}: Salary cannot be negative.")

    return errors


def main():
    try:
        with open(INPUT_FILE, "r") as file:
            data = json.load(file)

        if not isinstance(data, list):
            print("Error: JSON root must contain a list.")
            return

        seen_ids = set()
        all_errors = []
        valid_records = 0

        for index, employee in enumerate(data, start=1):
            errors = validate_employee(employee, index, seen_ids)

            if errors:
                all_errors.extend(errors)
            else:
                valid_records += 1

        report = {
            "total_records": len(data),
            "valid_records": valid_records,
            "invalid_records": len(data) - valid_records,
            "errors": all_errors
        }

        with open(OUTPUT_FILE, "w") as file:
            json.dump(report, file, indent=4)

        print("\n===== JSON VALIDATION REPORT =====")
        print("Total Records  :", len(data))
        print("Valid Records  :", valid_records)
        print("Invalid Records:", len(data) - valid_records)

        for error in all_errors:
            print("-", error)

        print("\nReport saved:", OUTPUT_FILE)

    except FileNotFoundError:
        print("Error: employees.json not found.")

    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")


if __name__ == "__main__":
    main()

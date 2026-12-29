
import csv
from pathlib import Path

# Project folder locations
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "Input" / "practice-data.csv"
OUTPUT_DIR = BASE_DIR / "Output"
OUTPUT_FILE = OUTPUT_DIR / "sensor_logic_test_results.csv"
VALIDATION_FILE = OUTPUT_DIR / "validation_results.csv"

# Supported sensor types
ALLOWED_SENSORS = {"voltage", "current", "temperature"}


def test_sensor(sample):
    required_fields = [
        "sample_id",
        "timestamp",
        "sensor",
        "value",
        "threshold",
        "status"
    ]

    # Check required fields
    for field in required_fields:
        if field not in sample or not str(sample[field]).strip():
            return "INVALID", f"Missing or empty field: {field}"

    # Check sensor type
    sensor = sample["sensor"].strip().lower()

    if sensor not in ALLOWED_SENSORS:
        return "INVALID", "Unsupported sensor type"

    # Check numeric values
    try:
        value = float(sample["value"])
        threshold = float(sample["threshold"])
    except (ValueError, TypeError):
        return "INVALID", "Value or threshold is not numeric"

    # Check for non-finite values
    import math
    if not math.isfinite(value) or not math.isfinite(threshold):
        return "INVALID", "Value or threshold is not finite"

    # Apply sensor threshold logic
    if value > threshold:
        return "ALERT", "Value exceeds threshold"

    return "NORMAL", "Value is within threshold"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    results = []

    # Read supplied practice dataset
    with open(INPUT_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for sample in reader:
            state, message = test_sensor(sample)

            results.append({
                "sample_id": sample.get("sample_id", ""),
                "sensor": sample.get("sensor", ""),
                "value": sample.get("value", ""),
                "threshold": sample.get("threshold", ""),
                "tested_state": state,
                "test_message": message
            })

    # Save sensor logic test output
    output_fields = [
        "sample_id",
        "sensor",
        "value",
        "threshold",
        "tested_state",
        "test_message"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=output_fields)
        writer.writeheader()
        writer.writerows(results)

    # Additional validation test cases
    validation_cases = [
        {
            "test_id": "T01",
            "description": "Normal input",
            "sample": {
                "sample_id": "TEST01",
                "timestamp": "2026-12-29T09:00:00",
                "sensor": "voltage",
                "value": "42",
                "threshold": "60",
                "status": "NORMAL"
            },
            "expected": "NORMAL"
        },
        {
            "test_id": "T02",
            "description": "Missing value",
            "sample": {
                "sample_id": "TEST02",
                "timestamp": "2026-12-29T09:00:00",
                "sensor": "voltage",
                "value": "",
                "threshold": "60",
                "status": "NORMAL"
            },
            "expected": "INVALID"
        },
        {
            "test_id": "T03",
            "description": "Unsupported sensor",
            "sample": {
                "sample_id": "TEST03",
                "timestamp": "2026-12-29T09:00:00",
                "sensor": "pressure",
                "value": "42",
                "threshold": "60",
                "status": "NORMAL"
            },
            "expected": "INVALID"
        },
        {
            "test_id": "T04",
            "description": "Value equals threshold",
            "sample": {
                "sample_id": "TEST04",
                "timestamp": "2026-12-29T09:00:00",
                "sensor": "voltage",
                "value": "60",
                "threshold": "60",
                "status": "NORMAL"
            },
            "expected": "NORMAL"
        },
        {
            "test_id": "T05",
            "description": "Value exceeds threshold",
            "sample": {
                "sample_id": "TEST05",
                "timestamp": "2026-12-29T09:00:00",
                "sensor": "voltage",
                "value": "61",
                "threshold": "60",
                "status": "ALERT"
            },
            "expected": "ALERT"
        },
        {
            "test_id": "T06",
            "description": "Non-numeric value",
            "sample": {
                "sample_id": "TEST06",
                "timestamp": "2026-12-29T09:00:00",
                "sensor": "voltage",
                "value": "abc",
                "threshold": "60",
                "status": "NORMAL"
            },
            "expected": "INVALID"
        }
    ]

    validation_results = []

    for case in validation_cases:
        observed, message = test_sensor(case["sample"])

        validation_results.append({
            "test_id": case["test_id"],
            "description": case["description"],
            "expected": case["expected"],
            "observed": observed,
            "result": "PASS" if observed == case["expected"] else "FAIL",
            "details": message
        })

    validation_fields = [
        "test_id",
        "description",
        "expected",
        "observed",
        "result",
        "details"
    ]

    with open(VALIDATION_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=validation_fields)
        writer.writeheader()
        writer.writerows(validation_results)

    # Display summary
    normal = sum(r["tested_state"] == "NORMAL" for r in results)
    alert = sum(r["tested_state"] == "ALERT" for r in results)
    invalid = sum(r["tested_state"] == "INVALID" for r in results)

    passed = sum(r["result"] == "PASS" for r in validation_results)
    failed = sum(r["result"] == "FAIL" for r in validation_results)

    print("\nSENSOR LOGIC TEST COMPLETED")
    print("---------------------------")
    print("Total input records:", len(results))
    print("Normal:", normal)
    print("Alert:", alert)
    print("Invalid:", invalid)

    print("\nVALIDATION TEST RESULTS")
    print("-----------------------")
    print("Total tests:", len(validation_results))
    print("Passed:", passed)
    print("Failed:", failed)

    print("\nOutput files:")
    print(OUTPUT_FILE)
    print(VALIDATION_FILE)


if __name__ == "__main__":
    main()

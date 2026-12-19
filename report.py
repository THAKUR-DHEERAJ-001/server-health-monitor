#!/bin/python3


from datetime import datetime


def generate_report(results, report_path):
    """Generate a timestamped health report."""

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(report_path, "w") as file:
        file.write("===== SERVER HEALTH REPORT =====\n")
        file.write(f"Generated: {timestamp}\n\n")

        for result in results:
            file.write(
                f'{result["metric"]}: '
                f'{result["value"]}% | '
                f'Threshold: {result["threshold"]}% | '
                f'Status: {result["status"]}\n'
            )

        overall_status = (
            "WARNING"
            if any(r["status"] == "WARNING" for r in results)
            else "HEALTHY"
        )

        file.write(f"\nOverall Status: {overall_status}\n")

    return overall_status


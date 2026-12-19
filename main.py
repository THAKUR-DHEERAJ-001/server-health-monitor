#!/bin/python3


import argparse
import logging
import sys

from monitor import (
    load_config,
    validate_config,
    setup_logging,
    run_health_checks
)

from report import generate_report


def parse_arguments():

    parser = argparse.ArgumentParser(
        description="SRE Server Health Monitoring Tool"
    )

    parser.add_argument(
        "--path",
        default=None,
        help="Filesystem path to monitor"
    )

    parser.add_argument(
        "--threshold",
        type=float,
        default=None,
        help="Warning threshold for CPU, memory and disk"
    )

    args = parser.parse_args()

    if args.threshold is not None:
        if not 1 <= args.threshold <= 100:
            parser.error("threshold must be between 1 and 100")

    return args


def main():

    try:
        args = parse_arguments()

        config = load_config()
        validate_config(config)

        if args.path is not None:
            config["monitoring"]["disk_path"] = args.path

        if args.threshold is not None:
            for metric in config["thresholds"]:
                config["thresholds"][metric] = args.threshold

        setup_logging(config)

        logging.info("Starting server health monitoring")

        results = run_health_checks(config)

        for result in results:

            message = (
                f'{result["metric"]}: {result["value"]}% '
                f'(threshold: {result["threshold"]}%)'
            )

            if result["status"] == "WARNING":
                logging.warning(message)
            else:
                logging.info(message)

        report_path = config["reports"]["report_file"]

        overall_status = generate_report(results, report_path)

        logging.info("Overall status: %s", overall_status)
        logging.info("Health monitoring completed")

        print("\n===== HEALTH CHECK RESULTS =====")

        for result in results:
            print(
                f'{result["metric"]}: '
                f'{result["value"]}% | '
                f'Threshold: {result["threshold"]}% | '
                f'Status: {result["status"]}'
            )

        print("\nOverall Status:", overall_status)
        print("Report saved:", report_path)

        if overall_status == "WARNING":
            return 1

        return 0

    except Exception as error:
        logging.exception("Health monitoring failed")
        print("Health monitoring failed:", error)
        return 2


if __name__ == "__main__":
    sys.exit(main())


#!/bin/python3

import logging
import json

from system_info import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage
)

def setup_logging(config):
    logging.basicConfig(
        filename=config["logging"]["log_file"],
        level=getattr(logging, config["logging"]["level"]),
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True
    )

def load_config():
    """Load monitoring configuration from JSON."""

    with open("config.json", "r") as file:
        return json.load(file)


def validate_config(config):

    required_sections = [
        "thresholds",
        "monitoring",
        "logging",
        "reports"
    ]

    for section in required_sections:
        if section not in config:
            raise ValueError(
                f"Missing configuration section: {section}"
            )

    for metric in ["cpu", "memory", "disk"]:

        if metric not in config["thresholds"]:
            raise ValueError(
                f"Missing threshold for {metric}"
            )

        threshold = config["thresholds"][metric]

        if not isinstance(threshold, (int, float)):
            raise ValueError(
                f"Invalid threshold for {metric}"
            )

        if not 1 <= threshold <= 100:
            raise ValueError(
                f"Threshold for {metric} must be between 1 and 100"
            )

    if not config["monitoring"].get("disk_path"):
        raise ValueError("Disk path cannot be empty")


def check_threshold(name, value, threshold):
    """Compare metric against its warning threshold."""

    if value >= threshold:
        status = "WARNING"
    else:
        status = "OK"

    return {
        "metric": name,
        "value": value,
        "threshold": threshold,
        "status": status
    }


def run_health_checks(config):

    thresholds = config["thresholds"]
    disk_path = config["monitoring"]["disk_path"]
    cpu_interval = config["monitoring"]["cpu_interval"]

    cpu = get_cpu_usage(cpu_interval)
    memory = get_memory_usage()
    disk = get_disk_usage(disk_path)

    results = [
        check_threshold("CPU", cpu, thresholds["cpu"]),
        check_threshold("Memory", memory, thresholds["memory"]),
        check_threshold("Disk", disk, thresholds["disk"])
    ]

    return results


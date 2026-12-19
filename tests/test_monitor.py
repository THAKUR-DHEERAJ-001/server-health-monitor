#!/bin/python3


import unittest

from monitor import check_threshold, validate_config


class TestHealthMonitor(unittest.TestCase):

    def test_healthy_threshold(self):

        result = check_threshold("CPU", 40, 80)

        self.assertEqual(result["status"], "OK")

    def test_warning_threshold(self):

        result = check_threshold("CPU", 90, 80)

        self.assertEqual(result["status"], "WARNING")

    def test_threshold_boundary(self):

        result = check_threshold("CPU", 80, 80)

        self.assertEqual(result["status"], "WARNING")

    def test_valid_config(self):

        config = {
            "thresholds": {
                "cpu": 80,
                "memory": 85,
                "disk": 80
            },
            "monitoring": {
                "disk_path": "/",
                "cpu_interval": 1
            },
            "logging": {
                "log_file": "logs/health_monitor.log",
                "level": "INFO"
            },
            "reports": {
                "report_file": "reports/health_report.txt"
            }
        }

        validate_config(config)

    def test_missing_disk_threshold(self):

        config = {
            "thresholds": {
                "cpu": 80,
                "memory": 85
            },
            "monitoring": {
                "disk_path": "/"
            },
            "logging": {},
            "reports": {}
        }

        with self.assertRaises(ValueError):
            validate_config(config)


if __name__ == "__main__":
    unittest.main()


#!/bin/python3


import unittest
from unittest.mock import patch, mock_open
from collections import namedtuple

from system_info import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage
)


class TestSystemInfo(unittest.TestCase):

    # Test 1: CPU usage calculation
    @patch("system_info.time.sleep")
    @patch("builtins.open")
    def test_cpu_usage(self, mock_file, mock_sleep):

        cpu_first = "cpu 100 0 50 800 50 0 0 0 0 0\n"
        cpu_second = "cpu 150 0 70 900 80 0 0 0 0 0\n"

        mock_file.side_effect = [
            mock_open(read_data=cpu_first).return_value,
            mock_open(read_data=cpu_second).return_value
        ]

        result = get_cpu_usage(interval=1)

        self.assertEqual(result, 35.0)
        mock_sleep.assert_called_once_with(1)

    # Test 2: CPU calculation with no counter change
    @patch("system_info.time.sleep")
    @patch("builtins.open")
    def test_cpu_zero_difference(self, mock_file, mock_sleep):

        cpu_data = "cpu 100 0 50 800 50 0 0 0 0 0\n"

        mock_file.side_effect = [
            mock_open(read_data=cpu_data).return_value,
            mock_open(read_data=cpu_data).return_value
        ]

        with self.assertRaises(RuntimeError):
            get_cpu_usage(interval=1)

    # Test 3: Memory usage calculation
    @patch(
        "builtins.open",
        mock_open(read_data=
            "MemTotal: 1000 kB\n"
            "MemAvailable: 600 kB\n"
        )
    )
    def test_memory_usage(self):

        result = get_memory_usage()

        self.assertEqual(result, 40.0)

    # Test 4: Invalid total memory
    @patch(
        "builtins.open",
        mock_open(read_data=
            "MemTotal: 0 kB\n"
            "MemAvailable: 0 kB\n"
        )
    )
    def test_invalid_total_memory(self):

        with self.assertRaises(RuntimeError):
            get_memory_usage()

    # Test 5: Disk usage calculation
    @patch("system_info.shutil.disk_usage")
    def test_disk_usage(self, mock_disk):

        DiskUsage = namedtuple(
            "DiskUsage", ["total", "used", "free"]
        )

        mock_disk.return_value = DiskUsage(
            total=1000,
            used=500,
            free=500
        )

        result = get_disk_usage("/")

        self.assertEqual(result, 50.0)
        mock_disk.assert_called_once_with("/")

    # Test 6: Invalid disk capacity
    @patch("system_info.shutil.disk_usage")
    def test_invalid_disk_capacity(self, mock_disk):

        DiskUsage = namedtuple(
            "DiskUsage", ["total", "used", "free"]
        )

        mock_disk.return_value = DiskUsage(
            total=0,
            used=0,
            free=0
        )

        with self.assertRaises(RuntimeError):
            get_disk_usage("/")


if __name__ == "__main__":
    unittest.main()


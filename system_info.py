#!/bin/python3

import time


def get_cpu_usage(interval=1):
    """Calculate CPU utilization over a sampling interval."""

    def read_cpu_times():
        with open("/proc/stat", "r") as file:
            values = file.readline().split()[1:]

        values = [int(value) for value in values]

        total = sum(values)
        idle = values[3] + values[4]

        return total, idle

    total1, idle1 = read_cpu_times()

    time.sleep(interval)

    total2, idle2 = read_cpu_times()

    total_difference = total2 - total1
    idle_difference = idle2 - idle1

    if total_difference <= 0:
        raise RuntimeError("Unable to calculate CPU usage")

    cpu_usage = (
        (total_difference - idle_difference)
        / total_difference
    ) * 100

    return round(cpu_usage, 2)


def get_memory_usage():
    """Calculate memory utilization percentage."""

    memory = {}

    with open("/proc/meminfo", "r") as file:
        for line in file:
            key, value = line.split(":", 1)
            memory[key] = int(value.strip().split()[0])

    total = memory["MemTotal"]
    available = memory["MemAvailable"]

    if total <= 0:
        raise RuntimeError("Invalid total memory")

    used = total - available

    memory_usage = (used / total) * 100

    return round(memory_usage, 2)


import shutil


def get_disk_usage(path="/"):
    """Calculate disk utilization percentage."""

    disk = shutil.disk_usage(path)

    if disk.total <= 0:
        raise RuntimeError("Invalid disk capacity")

    disk_usage = (disk.used / disk.total) * 100

    return round(disk_usage, 2)


if __name__ == "__main__":

    print("===== SERVER HEALTH METRICS =====")

    cpu = get_cpu_usage()
    memory = get_memory_usage()
    disk = get_disk_usage("/")

    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory}%")
    print(f"Disk Usage: {disk}%")

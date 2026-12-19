# SRE Server Health Monitoring Tool

## 1. Overview

A Python-based server health monitoring tool that collects CPU, memory and disk utilization, compares the readings against configurable warning thresholds, and generates health reports.

## 2. Features

- CPU utilization monitoring.
- Memory utilization monitoring.
- Disk utilization monitoring.
- Configurable warning thresholds through `config.json`.
- Command-line arguments using `argparse`.
- Logging of monitoring results and errors.
- Health report generation.
- Exit codes for healthy, warning and failed executions.
- Unit tests using Python's built-in `unittest` framework.

## 3. Project Structure

```text
server-health-monitor/
├── config.json
├── main.py
├── monitor.py
├── report.py
├── system_info.py
├── README.md
├── logs/
│   └── health_monitor.log
├── reports/
│   └── health_report.txt
└── tests/
    ├── test_monitor.py
    └── test_system_info.py
```

## 4. Requirements

- Linux system
- Python 3
- No third-party Python packages required for the current implementation

## 5. Configuration

Edit `config.json` to configure CPU, memory and disk warning thresholds.

Example:

```json
{
    "thresholds": {
        "cpu": 80,
        "memory": 85,
        "disk": 80
    }
}
```

The actual configuration file may contain additional monitoring, logging and report settings.

## 6. Usage

Run with default settings:

```bash
python3 main.py
```

Monitor a specific filesystem path:

```bash
python3 main.py --path /home
```

Override all three metric thresholds:

```bash
python3 main.py --threshold 70
```

Display command-line help:

```bash
python3 main.py --help
```

## 7. Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | Health checks completed without warnings |
| 1 | One or more warning thresholds exceeded |
| 2 | Execution or configuration failure |

## 8. Logs and Reports

- Log file: `logs/health_monitor.log`
- Health report: `reports/health_report.txt`

## 9. Unit Testing

Run all tests:

```bash
python3 -m unittest discover -s tests -v
```

The current test suite covers threshold validation, configuration validation, CPU utilization, memory utilization and disk utilization, including selected error conditions.

## 10. Learning Outcomes

This project demonstrates practical experience with:

- Python automation
- Linux system monitoring
- Configuration management using JSON
- Command-line interfaces
- Exception handling
- Logging
- Unit testing and mocking
- Exit-code-based monitoring
- Basic SRE operational practices

## 11. Limitations

This is a learning project and a basic single-run health checker. It does not provide continuous monitoring, historical metrics storage, alert delivery, or a centralized dashboard.

## Future Improvements

- Add AWS integration
- Add Docker support
- Implement continuous monitoring
- 

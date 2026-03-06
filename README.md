# Security Log Analyzer

A Python-based security log analyzer that detects suspicious login activity such as repeated failed login attempts and potential brute-force attacks from suspicious IP addresses.

---

## Project Overview

Security log analysis is an important task in Security Operations Centers (SOC).  
This project demonstrates how authentication logs can be analyzed to detect suspicious activity such as multiple failed login attempts.

The script reads a log file, counts failed login attempts, and alerts when a possible brute-force attack is detected.

---

## Features

- Detects failed login attempts
- Identifies suspicious IP addresses
- Alerts for possible brute-force attacks
- Simple and beginner-friendly SOC-style cybersecurity project

---

## Technologies Used

- Python

---

## How It Works

The script reads a log file and searches for `LOGIN_FAILED` events.

Each failed login attempt is counted for the corresponding IP address.

If an IP address has **three or more failed login attempts**, the tool generates an alert indicating a possible brute-force attack.

### Example Output

```
Suspicious Activity Report

ALERT: Possible brute-force attack from IP 192.168.1.25 (3 failed attempts)
Warning: Failed login attempts from IP 192.168.1.45 (2 attempts)
```

---

## Project Structure

```
LogAnalyzer/
│
├── log_analyzer.py
├── sample_logs.txt
└── README.md
```

---

## Installation

Make sure Python is installed on your system.

Check Python version:

```
python --version
```

No additional libraries are required for this project.

---

## Usage

Run the log analyzer script:

```
python log_analyzer.py
```

The program will analyze the log file and display suspicious activity detected in the logs.

---

## Example Use Cases

- Security log monitoring
- Detecting brute-force login attempts
- Learning basic SOC analysis techniques
- Cybersecurity education

---

## Disclaimer

This project is created for **educational purposes only**.  
Only analyze logs from systems you own or have permission to monitor.

---

## Author

Godwin Joe Dionisus  
Cybersecurity | Networking | Ethical Hacking

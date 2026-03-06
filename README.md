\# Security Log Analyzer



A simple Python tool that analyzes login logs and detects suspicious activity such as repeated failed login attempts.



---



\## Project Overview



Security log analysis is a common task in Security Operations Centers (SOC).  

This project demonstrates how to analyze authentication logs and detect possible brute-force attacks.



---



\## Features



\- Detect failed login attempts

\- Identify suspicious IP addresses

\- Detect possible brute-force attacks

\- Beginner-friendly SOC style project



---



\## Technologies Used



\- Python



---



\## How It Works



The script reads a log file and searches for \*\*LOGIN\_FAILED\*\* events.



It counts the number of failed login attempts from each IP address.



If an IP has \*\*3 or more failed attempts\*\*, the tool generates a brute-force alert.



Example output:



```

Suspicious Activity Report



ALERT: Possible brute-force attack from IP 192.168.1.25 (3 failed attempts)

Warning: Failed login attempts from IP 192.168.1.45 (2 attempts)

```



---



\## Usage



Run the analyzer:



```

python log\_analyzer.py

```



---



\## Disclaimer



This project is created for \*\*educational cybersecurity learning purposes only\*\*.



---



\## Author



Godwin Joe Dionisus

Cybersecurity | Networking | Ethical Hacking


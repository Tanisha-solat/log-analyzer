# Log Analyzer 🛡️

A Python tool that reads a server log file, finds failed login attempts, and flags IP addresses that may be running a brute-force attack.

## What it does
- Reads a server log file line by line
- Filters only FAILED login attempts
- Extracts the IP address from each failed attempt
- Counts failed attempts per IP using a dictionary
- Flags any IP with 3 or more failures as SUSPICIOUS

## Example output
```
192.168.1.5 -> 3
SUSPICIOUS: 192.168.1.5
172.16.0.9 -> 1
```
## How to run
python log_analyzer.py

## What I learned
File handling, string parsing (split/replace), dictionaries for counting, and how SOC analysts detect brute-force attacks from log data.

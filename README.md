# Python Network Scanner

A small python project on scanning ports and formatting them into json or html files. Made to start learning about network security. It is basically nmap, but with formatting

# Disclaimer 
**This tool is intended for educational purposes and testing on your own devices or authorized lab networks only.**

## Features
-Resolves hostnames and IPv4 addresses through python package 'socket'

-Scans TCP ports range inputted by the user

-Identifies service names

-Display in formatted table

-Saves results to 'results.json' and 'report.html'

-Handles invalid inputs, DNS lookup errors and file write errors 
## Stack
**Python 3** (python packages like sys to exit, socket to connect to ports, json, and datetime to export to json)
## Usage
```bash
python3 main.py
```
## Example output
```
Enter host or IP: 127.0.0.1
Enter start port: 7999
Enter end port: 8001

Target: 127.0.0.1

PORT     STATE       SERVICE
7999     CLOSED      irdmi2
8000     OPEN        irdmi
8001     CLOSED      vcom-tunnel

Scan completed.
Report saved: results.json
HTML report saved: report.html
```

## Reports
After each scan, two files are created in the working directory:

**results.json** — structured report containing target, timestamp, and a list of scanned ports with their states and services.

**report.html** — HTML table highlighting OPEN ports in green and CLOSED ports in gray.


## What I learned through this project (reflection)
I refreshed my knowledge on DNS, ports, IPv4 and IPv6. I learned more deeply about TCP and UDP ports. A little bit of python package 'socket'.
How to export results to html or json.

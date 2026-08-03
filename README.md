# Mini Network Scanner

A Python-based TCP port scanner with service detection and banner grabbing.

## Overview

Mini Network Scanner is a cybersecurity project developed in Python to understand network scanning concepts.

The tool scans TCP ports, detects open services, and attempts to retrieve service banners using socket programming.

## Features

- TCP port scanning
- Multi-threaded scanning for improved performance
- Open port detection
- Service identification
- Banner grabbing
- Scan report generation

## Technologies

- Python 3
- Socket Programming
- TCP/IP Networking
- Threading
- Linux

## Installation

Clone the repository:

```bash
git clone https://github.com/ali-mortada/mini-network-scanner.git
```

Move into the project directory:

```bash
cd mini-network-scanner
```

## Usage

Run the scanner:

```bash
python3 mini_scanner.py
```

Enter the target information:

```text
Enter target IP: 127.0.0.1
Start port: 1
End port: 10000
```

## Example Output

```text
================================
       Mini Network Scanner
================================

[+] Port 8080 OPEN | HTTP
    Server: SimpleHTTP/0.6 Python/3.13.2

================================
          Scan Finished
================================
```

## Project Structure

```text
mini-network-scanner/
│
├── mini_scanner.py
├── README.md
└── .gitignore
```

## Skills Demonstrated

- Network reconnaissance
- TCP socket communication
- Client-server architecture
- Multi-threading
- Service enumeration

## Future Improvements

- UDP scanning support
- Advanced service detection
- GUI interface
- Export reports in multiple formats

## Disclaimer

This project is created for educational purposes only.

Only scan systems you own or have explicit permission to test.

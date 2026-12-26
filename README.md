# Python Port Scanner

A simple TCP connect scanner written to learn Python and networking.

## Features
- Scans a range of ports on a target IP
- Shows open ports
- Rejects invalid port input

## Usage
```
python scanner_v3.py
```

## How it works
It attempts a full TCP handshake on each port using `connect_ex`.

## Note
Scan only systems you own or have written permission to test.
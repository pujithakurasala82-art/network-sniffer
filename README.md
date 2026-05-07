# Basic Network Sniffer Project

This project captures network packets using **Scapy** and displays:
- Source IP and destination IP
- Source and destination ports
- Protocol type (TCP, UDP, ICMP, others)
- Packet length
- Payload preview in hex and ASCII
- Optional saving to a `.pcap` file

## Files
- `sniffer.py` - main packet sniffer program
- `requirements.txt` - Python dependency list
- `run_examples.sh` - ready-to-use example commands

## Features
- Capture live packets from a selected network interface
- Filter traffic using BPF filters such as `tcp`, `udp`, `port 80`
- Preview payload contents safely
- Save captured traffic for later Wireshark analysis
- List available network interfaces

## Requirements
- Python 3.9+
- Administrator/root privileges for packet capture
- Npcap on Windows, or libpcap on Linux

## Installation

### 1) Create a virtual environment
#### Linux/macOS
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Windows
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2) Install packet capture driver if needed
- **Windows**: install [Npcap](https://npcap.com/) and enable WinPcap compatibility during setup.
- **Linux**: install libpcap tools if missing.
  - Ubuntu/Debian:
  ```bash
  sudo apt update
  sudo apt install python3-pip libpcap-dev tcpdump
  ```

## Usage

### List interfaces
```bash
python sniffer.py --list-interfaces
```

### Capture 10 packets on default interface
```bash
sudo python sniffer.py -c 10
```

### Capture only TCP traffic
```bash
sudo python sniffer.py -i eth0 -f tcp
```

### Capture HTTP traffic and save it
```bash
sudo python sniffer.py -i eth0 -f "port 80" -c 25 --save capture.pcap
```

### Show more payload bytes
```bash
sudo python sniffer.py --payload-bytes 64
```

## Example Output
```text
==========================================================================================
Time      : 2026-05-07 08:00:11
Source    : 192.168.1.5:51534
Destination: 142.250.183.14:443
Protocol  : TCP
Length    : 74 bytes
PayloadHex: 16 03 01 02 00 01 00 ...
PayloadTxt: ............
```

## How it works
1. Scapy listens on a network interface in real time.
2. Each packet is inspected layer by layer.
3. The script extracts IP, protocol, ports, and raw payload.
4. Payload is shown as both hexadecimal and ASCII preview.
5. Captured packets can optionally be written to a PCAP file.

## Notes
- Run with `sudo` on Linux/macOS or Administrator PowerShell/CMD on Windows.
- Some interfaces may not show traffic unless the correct interface is chosen.
- Promiscuous mode can be enabled with `--promisc`.
- HTTPS payloads are usually encrypted, so readable content may not appear.

## For your project report
You can explain that the sniffer helps you:
- Understand packet structure
- Observe how source and destination addressing works
- Identify common transport protocols
- Inspect raw payload previews
- Learn how traffic moves across a network

## Ethical use
Use this sniffer only on networks and devices you own or are authorized to test.

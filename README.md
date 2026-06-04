# Network Scanner and Real-Time Packet Analyzer

## Project Overview

This project is a Python-based cybersecurity toolkit that combines network discovery and real-time packet analysis.

The Network Scanner identifies active devices on a local network using ARP requests and displays their IP and MAC addresses.

The Packet Analyzer captures live network traffic and displays important packet information such as source IP, destination IP, protocol type, and packet size.

## Features

* Active device discovery
* ARP-based network scanning
* Real-time packet capture
* Protocol identification (TCP, UDP, ICMP, IGMP)
* Source and destination IP analysis
* Packet size monitoring
* Menu-driven interface

## Technologies Used

* Python
* Scapy
* Npcap
* VS Code

## Project Structure

main.py

scanner.py

packet_sniffer.py

requirements.txt

README.md

## Installation

Install dependencies:

pip install -r requirements.txt

Run the project:

python main.py

## Usage

1. Select Network Scanner to discover active devices.
2. Select Packet Analyzer to monitor live network traffic.
3. Select Exit to close the application.

## Cybersecurity Concepts Demonstrated

* ARP (Address Resolution Protocol)
* Packet Sniffing
* Network Discovery
* TCP/IP Protocol Analysis
* MAC Address Resolution
* Network Monitoring

## Sample Output

Active Devices

IP: 192.168.1.1

MAC: xx:xx:xx:xx

Packet Number: 1

Source IP: 192.168.1.36

Destination IP: 142.251.154.119

Protocol: UDP

Packet Size: 71 bytes

## Author

Thanvi Shetty

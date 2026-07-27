# 🛡️ ARP Spoofing Packet Sniffer & Detector

A real-time network security tool built in Python using **Scapy**. It continuously sniffs ARP packets on the local area network (LAN) and detects **Man-in-the-Middle (MITM) / ARP Spoofing** attacks by dynamically verifying IP-to-MAC address mappings.

---

## 📌 Overview

ARP (Address Resolution Protocol) spoofing is a technique where an attacker sends falsified ARP messages over a local area network to associate their MAC address with the IP address of a legitimate network device (such as the default gateway).

This tool acts as an automated IDS (Intrusion Detection System) on Layer 2 to detect such anomalies in real-time.

### How It Works:
1. **Passive Sniffing:** Captures incoming ARP response packets (`op == 2`) across network interfaces.
2. **Identity Extraction:** Extracts the sender's IP address and claimed MAC address.
3. **Dynamic Verification:** Issues a separate targeted ARP query to resolve the legitimate hardware MAC address of the sender IP.
4. **MAC Caching:** Caches legitimate IP-to-MAC mappings in memory to avoid redundant network queries and prevent stack overflows.
5. **Threat Alert:** Compares the verified MAC against the claimed MAC. If a mismatch occurs, an instant security alert is flagged on the console.

---

## 🚀 Key Features

* **Real-Time Inspection:** Detects ARP poisoning attempts without noticeable network lag.
* **Smart Caching Engine:** Minimizes ARP query overhead by maintaining an in-memory IP-to-MAC lookup table.
* **Detailed Alerts:** Displays the victim's IP, authentic hardware MAC, and the attacker's spoofed MAC address.
* **Cross-Platform Support:** Runs on Windows, Linux, and macOS environments.

---

## 📁 Project Structure

```text
├── arp_spoofing_packet_snifer.py   # Main ARP Sniffer & Detector Script
├── test_attack.py                   # Attack Simulator Script for Verification
├── README.md                        # Documentation
└── .gitignore                       # File exclusion list for Git

```
🛠️ Prerequisites & Installation
1. Clone the Repository
First, clone this repository to your local machine using Git:

bash

```
git clone https://github.com/NSxSharpyy/arp_spoofing_packet_snifer.git
cd arp_spoofing_packet_snifer
```
2. Python Environment
Ensure Python 3.x is installed on your machine:

bash
```
python --version
```
3. Npcap Driver (Windows Users Only)
Windows requires Npcap to capture raw Layer-2 Ethernet frames:

Download Npcap from the official site: npcap.com

Run the setup and ensure "Install Npcap in WinPcap API-compatible Mode" is checked.

4. Install Dependencies
Install Scapy using pip:

Bash
pip install scapy
💻 Usage & Testing
⚠️ Note: Packet sniffing at Layer 2 requires Administrator / Root privileges.

Step 1: Run the Sniffer
Open Command Prompt / Terminal as Administrator and run:

bash
```
python arp_spoofing_packet_snifer.py
```
Step 2: Simulate an Attack
To verify the detector, open a second Administrative Terminal and execute the test attack script:

bash
```
python test_attack.py
```
📊 Sample Output
Plaintext
[*] Starting ARP Sniffer on all available interfaces...
[*] Waiting for ARP packets...

[DEBUG] Received ARP Response from IP: 10.59.152.30 | MAC: 5c:b4:7e:3b:85:d0
[DEBUG] Received ARP Response from IP: 10.59.152.30 | MAC: 5c:b4:7e:3b:85:d0

[!!!] ⚠️ ALERT: ARP SPOOFING DETECTED ⚠️ [!!!]


[*] IP Address: 10.59.152.30

[*] Real MAC Address: 5c:b4:7e:3b:85:d0

[*] Fake MAC Address (HACKER): aa:bb:cc:dd:ee:ff
----------------------------------------

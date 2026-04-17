# Network Checksum Analysis

## Objective
To validate packet checksums using Wireshark, manual computation, and Python (Scapy).

## Methods Used

### 1. Wireshark Validation
Checksum fields were verified using Wireshark’s built-in validation feature.

### 2. Manual Calculation
IPv4 header checksum was calculated manually using one's complement addition.

### 3. Scapy Automation
A Python script using Scapy was used to recalculate and verify checksums.

## Files
- `checksum.py` → Python script for checksum validation
- `capture.pcap` → Network capture file

## Conclusion
All three methods produced consistent results, confirming packet integrity. Any unverified checksums were due to checksum offloading at the NIC level.

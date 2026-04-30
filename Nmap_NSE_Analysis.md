# Network Reconnaissance & Vulnerability Analysis Lab

## Objective
Combine service detection with automated vulnerability scanning using Nmap Scripting Engine (NSE).

## Command Executed
sudo nmap -sV --script=vuln 10.0.2.15

## Technical Findings
- *Target IP:* 10.0.2.15 (Internal NAT IP)
- *Result:* 1000 filtered ports.
- *Analysis:* The system's firewall successfully identified and ignored the scanning probes. This demonstrates the "Stealth" and "Filtering" capabilities of modern Linux distributions (Kali's internal protection).

## Lessons Learned
- Understanding the difference between Open, Closed, and Filtered ports.
- The importance of firewall configuration in Network Forensics.

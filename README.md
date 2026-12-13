# Automated Linux Hardening & Compliance

A local infrastructure lab demonstrating automated OS hardening using **Ansible**, verified by a custom **Python** compliance scanner.

## Overview
This project simulates a real-world DevSecOps workflow:
1. **Provision:** Spins up an Ubuntu 22.04 target server using Docker.
2. **Harden:** Ansible enforces security policies (disabling SSH root login, enforcing 12-character passwords, installing auditd).
3. **Verify:** A Python script acts as a CI/CD compliance gate, checking the server for configuration drift.

## How to Run
1. Start the target server: `docker-compose up -d`
2. Apply the hardening playbook: `ansible-playbook -i inventory.ini playbook.yml`
3. Verify compliance: `python compliance_checker.py`

*(This project demonstrates skills aligned with my TCS experience in automating OS hardening and reducing configuration drift.)*
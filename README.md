# Fortinet Security Fabric & Secure SD-Branch (FortiGate + FortiSwitch + FortiAP)

Converged enterprise branch architecture uniting **FortiGate**, **FortiSwitch (FortiLink MCLAG)**, and **FortiAP (802.1X Enterprise Wi-Fi & Isolated Guest Portal)** with **Dynamic NAC VLAN Assignment** and **Security Fabric Automation Stitches** that auto-quarantine compromised hosts on critical IPS/AV alerts.

## Architecture Overview

![Fortinet Secure SD-Branch Architecture](docs/images/architecture.png)

## Deployment Workflow

![Fortinet Secure SD-Branch Deployment Flow](docs/images/deployment-flow.png)

## Repository Contents

| Path | Description |
|---|---|
| `configs/01-fortilink-mclag-vlans.conf` | FortiGate FortiLink MCLAG core trunk, managed VLAN interfaces (Corp, Wi-Fi, IoT, Quarantine), and DHCP/DNS services. |
| `configs/02-fortiswitch-nac-policies.conf` | Dynamic FortiSwitch NAC policies onboarding corporate devices vs printers/IoT into segmented VLANs automatically. |
| `configs/03-fortiap-8021x-and-guest-ssid.conf` | Enterprise WPA3/WPA2-Enterprise 802.1X SSID + Captive Portal Guest SSID with client-to-client isolation. |
| `configs/04-fabric-automation-stitches.conf` | Security Fabric Automation Stitches: auto-quarantine endpoint MAC on Critical IPS/Malware trigger + SOC webhook notification. |
| `automation/sdbranch_fabric_auditor.py` | Python CLI parser auditing FortiGate SD-Branch configs for missing NAC policies, insecure Wi-Fi encryption, or disabled quarantine stitches. |
| `runbooks/sdbranch-mclag-failover-sop.md` | Non-disruptive FortiSwitch MCLAG upgrade and NAC onboarding troubleshooting SOP. |


## Practical Notes

- Enable `intra-vap-privacy` on guest FortiAP SSIDs and test FortiSwitch MCLAG peer upgrades one switch at a time while watching `diagnose switch-controller switch-info mclag icl`.

## Real-World Enterprise Context (Saudi Arabia & Egypt)

Converged Secure SD-Branch deployment for regional offices in Jeddah, Dammam, or Alexandria integrating FortiGate NGFW, FortiSwitch MCLAG access switches via FortiLink, and FortiAP Wi-Fi with Dynamic NAC VLANs and automated IPS quarantine.

## Prerequisites & Target Environment

| Requirement | Specification |
|---|---|
| **Hardware** | FortiGate + 2x FortiSwitch (MCLAG capable) + FortiAPs on FortiOS 7.2/7.4 |
| **Identity** | Windows NPS / Entra ID / AD DS for 802.1X wireless and wired authentication |
| **Wiring** | Dedicated 10G FortiLink LAG ports + ICL trunk between core FortiSwitches |
| **Ports** | TCP 5246/5247 (CAPWAP), UDP 1812/1813 (RADIUS), FortiLink L2/L3 fabric |

## Quick-Start Implementation Steps

1. **Clone & Review Parameters:**
   ```bash
   git clone https://github.com/Eng-WaleedHassan/fortinet-secure-sdbranch-fortilink-fabric.git
   cd fortinet-secure-sdbranch-fortilink-fabric
   ```
2. **Stage & Apply Network/Firewall Configurations:**
   Take a full configuration backup first, update site IPs/ASNs/PSKs in `configs/01-fortilink-mclag-vlans.conf`, `configs/02-fortiswitch-nac-policies.conf`, `configs/03-fortiap-8021x-and-guest-ssid.conf`, and apply during the Friday 02:00–05:00 maintenance window.
3. **Execute Python Tooling / Audits:**
   ```bash
   python3 automation/sdbranch_fabric_auditor.py
   ```

## Post-Deployment Verification Commands

```bash
execute switch-controller get-conn-status && diagnose switch-controller switch-info mclag icl
execute wireless-controller wtp-status
diagnose user nac-policy list  # Verify dynamic VLAN assignment & quarantine
```

## KSA & Egypt Multi-Site Topology & IP Plan

![fortinet-secure-sdbranch-fortilink-fabric Topology](docs/images/topology-and-matrix.png)

## Enterprise IP Addressing & VLAN Allocation Plan (KSA & Egypt)

| Site / Segment | Subnet / CIDR | VLAN | Purpose & Security Zone |
|---|---|---|---|
| **Riyadh HQ — Core Servers & AD** | `10.10.10.0/24` | VLAN 10 | Domain Controllers, AD CS PKI, DNS/DHCP, Management |
| **Riyadh HQ — ERP & App Tier** | `10.10.20.0/24` | VLAN 20 | SQL Always On, VMware vCenter, ERP/SharePoint/RDS |
| **Riyadh HQ — Backup & Storage** | `10.10.30.0/24` | VLAN 30 | Veeam v12 Hardened Linux Immutable Repo, iSCSI/vSAN |
| **Cairo Operations / DR Site** | `10.20.10.0/24` | VLAN 10 | Cairo Local DC, Branch File Sync, Secondary Firewall |
| **Regional Branches (Jeddah/Dammam/Alex)** | `10.30.0.0/16` | VLAN 40 | Branch Users, POS/Kiosk, Branch Switching & Wi-Fi |
| **Azure UAE North Hub & Spokes** | `10.100.0.0/16` | Cloud VNet | GatewaySubnet, Azure Firewall, Private Endpoints, AVD |
| **Isolated OT / Medical IoT / Quarantine** | `10.90.0.0/24` | VLAN 90/999 | Zero-Trust Isolated Zone (No Direct Internet Egress) |


## Notion Workspace Integration

Import the bundled `notion/` folder (`notion/Notion-Project-Hub.md` + `notion/implementation-tasks.csv`) directly into **Notion** (*Settings → Import → Markdown & CSV*) for an interactive project hub and task board.

## Author, Services & Direct Contact

**Waleed Abdel Wanis Hassan Hassanin** — *Senior IT Infrastructure & Systems Engineer | Founder of ServaSpace*  
12+ years of hands-on enterprise experience across **Saudi Arabia (Riyadh — Council of Cooperative Societies, 2015–2024; Al Sabiqat Technical Consultant, 2024–Present)** and **Egypt (Cairo — Independent Senior Consultant & Founder of ServaSpace)**.

- **Personal CV & Portfolio Website:** [https://waleedhassan.servaspace.com](https://waleedhassan.servaspace.com) *(Official ATS Executive CV & PDF)*
- **Enterprise IT & Cloud Services:** [https://servaspace.com](https://servaspace.com)
- **WhatsApp (Primary):** [+20 103 7777 823](https://wa.me/201037777823)
- **WhatsApp (Secondary):** [+20 155 44 82 882](https://wa.me/201554482882)
- **LinkedIn:** [https://www.linkedin.com/in/Eng-WaleedHassan](https://www.linkedin.com/in/Eng-WaleedHassan)
- **GitHub:** [https://github.com/Eng-WaleedHassan](https://github.com/Eng-WaleedHassan)
- **Email:** [eng.waleedhassan12@gmail.com](mailto:eng.waleedhassan12@gmail.com)
- **Certifications:** Fortinet NSE 4 FortiOS (2026) | Microsoft SC-300, AZ-104, MD-102 (2026) | Cisco CCNP Enterprise | MCSE (Cloud, Productivity, SharePoint, Server) | MCSA | Veeam & VMware Enterprise Specialist

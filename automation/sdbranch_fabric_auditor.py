#!/usr/bin/env python3
"""
Fortinet Secure SD-Branch Configuration Compliance Auditor.
Checks FortiLink, NAC policies, WPA2/WPA3-Enterprise Wi-Fi, and Automation Stitches.
"""
import argparse
from pathlib import Path

CHECKS = [
    ("FortiLink Enabled", "set fortilink enable"),
    ("Device Identification Enabled", "set device-identification enable"),
    ("NAC Policy Configured", "config user nac-policy"),
    ("Enterprise 802.1X Wi-Fi", "wpa2-only-enterprise"),
    ("Guest Client Isolation", "set intra-vap-privacy enable"),
    ("Fabric Automation Stitch", "config system automation-stitch"),
]

def main():
    ap = argparse.ArgumentParser(description="Audit FortiGate SD-Branch configuration directory for security baseline.")
    ap.add_argument("--config-dir", required=True, help="Directory containing .conf files")
    args = ap.parse_args()

    combined = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in sorted(Path(args.config_dir).glob("*.conf")))
    print("# Fortinet Secure SD-Branch Compliance Audit\n")
    passed = 0
    for label, marker in CHECKS:
        ok = marker in combined
        if ok:
            passed += 1
        print(f"- [{'PASS' if ok else 'FAIL'}] {label}")
    print(f"\nScore: **{passed}/{len(CHECKS)}** baseline controls verified.")

if __name__ == "__main__":
    main()

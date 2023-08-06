# SD-Branch FortiSwitch MCLAG Upgrade & NAC Recovery SOP

1. Verify MCLAG peer-link state via `diagnose switch-controller switch-info mclag icl`.
2. Stage FortiSwitch firmware in FortiGate and upgrade one MCLAG peer at a time so dual-homed servers/APs experience zero downtime.
3. To release a quarantined host after SOC remediation, remove the MAC from `diagnose user quarantine list`.

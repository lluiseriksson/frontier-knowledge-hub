# Bluetooth Low Energy in the Crosshairs: An Open Advertising-Layer Dataset and Lessons Learned from Spam Attack Analysis (`arXiv:2612.15408`)

- **Cycle:** `#3432` | **Contrib:** `#26802` | **Sweep:** `#29893`
- **Opportunity ID:** `OPP-2026-12-11-29798`
- **Domain:** `Cryptography and Security (cs.CR); Emerging Technologies (cs.ET)`
- **Python Verifier (`-W error`):** [`verify_ble_advertising_spam_dataset.py`](./verify_ble_advertising_spam_dataset.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=92e5a32807ab98f20386f097c9a0dc6e43f4698ccb64ff97305f06e3befee388`
- **Lean 4.36.0 Module:** [`BleAdvertisingSpamDataset.lean`](./BleAdvertisingSpamDataset.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 100 ms BLE spammer traffic-rate parity with single laptop beacons (10 Hz = 600 pkt/min) while MAC address churn separates 1 vs 1/600, 37-byte legacy PDU header+payload geometry across channels 37-39, and >5.7M packet dataset coverage vs 6 prior benchmarks.

- Verified 3 exact-Q BLE security suites confirming 10 Hz rate indistinguishability vs 600x MAC churn gap, legacy 37-byte PDU limits, and 5.7M+ packet statistics
- Formalized 20 Init-only Lean 4.36.0 theorems including address_churn_spam_exceeds_benign, ble_legacy_pdu_max_payload, and forged_adv_channel_count (ALL_ZERO_BAD)

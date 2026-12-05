# Sweep #6622 — LEO-Assisted UAV-RIS Networks for Resilient Post-Disaster FR3 Communications: Constructive Lean 4 Universal Two-Hop NTN Relay Path Budget proving LEO-to-UAV backhaul `dLEO` and UAV-RIS-to-ground access hop `1 <= dUAV < dLEO` yield total two-hop path `dLEO < dLEO + dUAV` with strictly shorter access hop `1 <= dLEO - dUAV` and exact hop recovery `(dLEO + dUAV) - dLEO = dUAV`. (`arXiv:2612.06062`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Muddasir Rahim. Irfan Azam, Soumaya Cherkaoui ([arXiv:2612.06062](https://arxiv.org/abs/2612.06062))
- **Contribution:** `contributions/2026-12-04_leo-uav-ris-fr3-lean` (#6361)
- **Verification:** Python `0/0/0` (`167fef8349d4954c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Hop NTN Relay Path Budget proving LEO-to-UAV backhaul `dLEO` and UAV-RIS-to-ground access hop `1 <= dUAV < dLEO` yield total two-hop path `dLEO < dLEO + dUAV` with strictly shorter access hop `1 <= dLEO - dUAV` and exact hop recovery `(dLEO + dUAV) - dLEO = dUAV`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (LEO-Assisted UAV-RIS Two-Hop Post-Disaster FR3 Path-Length Conservation) (`0/0/0`):** exact arithmetic audit (`167fef8349d4954c`).

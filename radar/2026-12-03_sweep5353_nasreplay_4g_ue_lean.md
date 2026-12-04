# Sweep #5353 — NASReplayLab: An Experimental Analysis of Downlink NAS Replay Protection in the srsRAN 4G UE: Constructive Lean 4 Universal NAS-COUNT Replay Rejection proving that accepting a fresh downlink packet `cLast < cNew` and updating the watermark to `cNew` strictly rejects every earlier replayed packet `cOld <= cLast` (`¬ (cNew < cOld)`) (`arXiv:2612.05449`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Saad Kabir Uddin, Raihan Islam Arnob ([arXiv:2612.05449](https://arxiv.org/abs/2612.05449))
- **Contribution:** `contributions/2026-12-04_nasreplay-4g-ue-lean` (#5189)
- **Verification:** Python `0/0/0` (`8dc536f9aa4e9c95`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal NAS-COUNT Replay Rejection proving that accepting a fresh downlink packet `cLast < cNew` and updating the watermark to `cNew` strictly rejects every earlier replayed packet `cOld <= cLast` (`¬ (cNew < cOld)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (NASReplayLab 4G-UE Downlink NAS-COUNT Strict Replay-Rejection Criterion) (`0/0/0`):** exact arithmetic audit (`8dc536f9aa4e9c95`).

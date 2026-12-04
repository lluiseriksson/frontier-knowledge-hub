# UVIndoorLoc-RTT&RSSI: A New Multi-Scenario Dataset for Wi-Fi Fine Time Measurements Indoor Localization Problems: Constructive Lean 4 Universal clock-offset-invariant FTM round-trip identity proving adding constant AP clock bias `b` to `(t2, t3)` leaves `RTT = (t4 - t1) - (t3 - t2)` strictly invariant on `Int`

- **Original Paper:** Miguel Matey-Sanz, Sara Martín-Frechina, Juan Carlos Santamaría-Pedrón, Ignacio Miralles, Esther Dura, Jose M. Claver, [arXiv:2612.00110](https://arxiv.org/abs/2612.00110)
- **Date (UTC):** 2026-12-04T07:17:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d17257b9398b9354`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wifi_ftm_rtt_loc.py`](src/verify_wifi_ftm_rtt_loc.py), [`lean/WifiFtmRttLoc.lean`](lean/WifiFtmRttLoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Miguel Matey-Sanz, Sara Martín-Frechina, Juan Carlos Santamaría-Pedrón, Ignacio Miralles, Esther Dura, Jose M. Claver ([arXiv:2612.00110](https://arxiv.org/abs/2612.00110), *UVIndoorLoc-RTT&RSSI: A New Multi-Scenario Dataset for Wi-Fi Fine Time Measurements Indoor Localization Problems*) study UVIndoorLoc-RTT&RSSI: A New Multi-Scenario Dataset for Wi-Fi Fine Time Measurements Indoor Localization Problems.

## Our Verified Contribution

1. **Universal clock-offset-invariant FTM round-trip identity proving adding constant AP clock bias `b` to `(t2, t3)` leaves `RTT = (t4 - t1) - (t3 - t2)` strictly invariant on `Int` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (IEEE 802.11mc Wi-Fi Fine-Time-Measurement RTT Turnaround-Cancellation Law) (Python `0/0/0`, `d17257b9398b9354`):** exact-Q/integer verification.

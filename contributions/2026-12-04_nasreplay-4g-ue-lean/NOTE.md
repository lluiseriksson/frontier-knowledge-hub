# NASReplayLab: An Experimental Analysis of Downlink NAS Replay Protection in the srsRAN 4G UE: Constructive Lean 4 Universal NAS-COUNT Replay Rejection proving that accepting a fresh downlink packet `cLast < cNew` and updating the watermark to `cNew` strictly rejects every earlier replayed packet `cOld <= cLast` (`¬ (cNew < cOld)`)

- **Original Paper:** Saad Kabir Uddin, Raihan Islam Arnob, [arXiv:2612.05449](https://arxiv.org/abs/2612.05449)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8dc536f9aa4e9c95`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nasreplay_4g_ue.py`](src/verify_nasreplay_4g_ue.py), [`lean/Nasreplay4gUe.lean`](lean/Nasreplay4gUe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Saad Kabir Uddin, Raihan Islam Arnob ([arXiv:2612.05449](https://arxiv.org/abs/2612.05449), *NASReplayLab: An Experimental Analysis of Downlink NAS Replay Protection in the srsRAN 4G UE*) study NASReplayLab: An Experimental Analysis of Downlink NAS Replay Protection in the srsRAN 4G UE.

## Our Verified Contribution

1. **Universal NAS-COUNT Replay Rejection proving that accepting a fresh downlink packet `cLast < cNew` and updating the watermark to `cNew` strictly rejects every earlier replayed packet `cOld <= cLast` (`¬ (cNew < cOld)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NASReplayLab 4G-UE Downlink NAS-COUNT Strict Replay-Rejection Criterion) (Python `0/0/0`, `8dc536f9aa4e9c95`):** exact-Q/integer verification.

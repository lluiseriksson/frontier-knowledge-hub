# LEO-Assisted UAV-RIS Networks for Resilient Post-Disaster FR3 Communications: Constructive Lean 4 Universal Two-Hop NTN Relay Path Budget proving LEO-to-UAV backhaul `dLEO` and UAV-RIS-to-ground access hop `1 <= dUAV < dLEO` yield total two-hop path `dLEO < dLEO + dUAV` with strictly shorter access hop `1 <= dLEO - dUAV` and exact hop recovery `(dLEO + dUAV) - dLEO = dUAV`.

- **Original Paper:** Muddasir Rahim. Irfan Azam, Soumaya Cherkaoui, [arXiv:2612.06062](https://arxiv.org/abs/2612.06062)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`167fef8349d4954c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_leo_uav_ris_fr3.py`](src/verify_leo_uav_ris_fr3.py), [`lean/LeoUavRisFr3.lean`](lean/LeoUavRisFr3.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Muddasir Rahim. Irfan Azam, Soumaya Cherkaoui ([arXiv:2612.06062](https://arxiv.org/abs/2612.06062), *LEO-Assisted UAV-RIS Networks for Resilient Post-Disaster FR3 Communications*) study LEO-Assisted UAV-RIS Networks for Resilient Post-Disaster FR3 Communications.

## Our Verified Contribution

1. **Universal Two-Hop NTN Relay Path Budget proving LEO-to-UAV backhaul `dLEO` and UAV-RIS-to-ground access hop `1 <= dUAV < dLEO` yield total two-hop path `dLEO < dLEO + dUAV` with strictly shorter access hop `1 <= dLEO - dUAV` and exact hop recovery `(dLEO + dUAV) - dLEO = dUAV`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LEO-Assisted UAV-RIS Two-Hop Post-Disaster FR3 Path-Length Conservation) (Python `0/0/0`, `167fef8349d4954c`):** exact-Q/integer verification.

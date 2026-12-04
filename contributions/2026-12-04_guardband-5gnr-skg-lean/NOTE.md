# Entropy Bounded Secret Key Generation in a Live 5G NR Stack Guard-Band Extraction and an Emulated Channel Operating Envelope: Constructive Lean 4 Universal privacy-amplification budget law proving bounded reconciliation leakage (`hLeak < hRaw`) guarantees strictly positive extractable secret key (`1 <= hRaw - hLeak`) with exact closure `(hRaw - hLeak) + hLeak = hRaw`

- **Original Paper:** Sachinkumar B. Mallikarjun, Hans D. Schotten, [arXiv:2612.00344](https://arxiv.org/abs/2612.00344)
- **Date (UTC):** 2026-12-04T07:17:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a90698f953a31f3d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_guardband_5gnr_skg.py`](src/verify_guardband_5gnr_skg.py), [`lean/Guardband5gnrSkg.lean`](lean/Guardband5gnrSkg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sachinkumar B. Mallikarjun, Hans D. Schotten ([arXiv:2612.00344](https://arxiv.org/abs/2612.00344), *Entropy Bounded Secret Key Generation in a Live 5G NR Stack Guard-Band Extraction and an Emulated Channel Operating Envelope*) study Entropy Bounded Secret Key Generation in a Live 5G NR Stack Guard-Band Extraction and an Emulated Channel Operating Envelope.

## Our Verified Contribution

1. **Universal privacy-amplification budget law proving bounded reconciliation leakage (`hLeak < hRaw`) guarantees strictly positive extractable secret key (`1 <= hRaw - hLeak`) with exact closure `(hRaw - hLeak) + hLeak = hRaw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (5G NR Guard-Band Secret-Key Privacy-Amplification Conservation Law) (Python `0/0/0`, `a90698f953a31f3d`):** exact-Q/integer verification.

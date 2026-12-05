# From Qubit Readout to DRBG Seed: A Per-Backend, Held-Out Entropy Account of a Cloud Quantum Randomness Service on Superconducting Hardware: Constructive Lean 4 Universal Leftover-Hash Min-Entropy Budget proving extracted DRBG seed length `sOut <= hMin` leaves exact leftover security margin `hMin - sOut` conserving `sOut + (hMin - sOut) = hMin`, hitting zero security slack iff `sOut = hMin`.

- **Original Paper:** Hussain Billah, Nasrullah Masud, Md Murad Hossain Sarker, [arXiv:2612.06168](https://arxiv.org/abs/2612.06168)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`04117132da709d30`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qrng_drbg_ent.py`](src/verify_qrng_drbg_ent.py), [`lean/QrngDrbgEnt.lean`](lean/QrngDrbgEnt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hussain Billah, Nasrullah Masud, Md Murad Hossain Sarker ([arXiv:2612.06168](https://arxiv.org/abs/2612.06168), *From Qubit Readout to DRBG Seed: A Per-Backend, Held-Out Entropy Account of a Cloud Quantum Randomness Service on Superconducting Hardware*) study From Qubit Readout to DRBG Seed: A Per-Backend, Held-Out Entropy Account of a Cloud Quantum Randomness Service on Superconducting Hardware.

## Our Verified Contribution

1. **Universal Leftover-Hash Min-Entropy Budget proving extracted DRBG seed length `sOut <= hMin` leaves exact leftover security margin `hMin - sOut` conserving `sOut + (hMin - sOut) = hMin`, hitting zero security slack iff `sOut = hMin`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Superconducting Cloud QRNG Min-Entropy Extractor Security-Margin Identity) (Python `0/0/0`, `04117132da709d30`):** exact-Q/integer verification.

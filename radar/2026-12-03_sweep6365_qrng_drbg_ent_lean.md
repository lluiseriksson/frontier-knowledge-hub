# Sweep #6365 — From Qubit Readout to DRBG Seed: A Per-Backend, Held-Out Entropy Account of a Cloud Quantum Randomness Service on Superconducting Hardware: Constructive Lean 4 Universal Leftover-Hash Min-Entropy Budget proving extracted DRBG seed length `sOut <= hMin` leaves exact leftover security margin `hMin - sOut` conserving `sOut + (hMin - sOut) = hMin`, hitting zero security slack iff `sOut = hMin`. (`arXiv:2612.06168`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Hussain Billah, Nasrullah Masud, Md Murad Hossain Sarker ([arXiv:2612.06168](https://arxiv.org/abs/2612.06168))
- **Contribution:** `contributions/2026-12-04_qrng-drbg-ent-lean` (#6152)
- **Verification:** Python `0/0/0` (`04117132da709d30`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Leftover-Hash Min-Entropy Budget proving extracted DRBG seed length `sOut <= hMin` leaves exact leftover security margin `hMin - sOut` conserving `sOut + (hMin - sOut) = hMin`, hitting zero security slack iff `sOut = hMin`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Superconducting Cloud QRNG Min-Entropy Extractor Security-Margin Identity) (`0/0/0`):** exact arithmetic audit (`04117132da709d30`).

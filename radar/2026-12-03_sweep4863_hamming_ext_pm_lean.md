# Sweep #4863 — Systematizing Permutations for Binary Hamming and Extended Hamming Codes: Constructive Lean 4 Universal Extended-Hamming Redundancy Identity proving extending a `[n, k]` Hamming code with `r = n - k` parity checks by one overall parity bit to `[n + 1, k]` adds exactly one check bit (`(n + 1) - k = (n - k) + 1` whenever `k <= n`) (`arXiv:2612.04713`)

- **Date (UTC):** 2026-12-04T18:58:59Z
- **Original author(s):** Frank R. Kschischang ([arXiv:2612.04713](https://arxiv.org/abs/2612.04713))
- **Contribution:** `contributions/2026-12-04_hamming-ext-pm-lean` (#4717)
- **Verification:** Python `0/0/0` (`ff1a6d3a39c7445f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Extended-Hamming Redundancy Identity proving extending a `[n, k]` Hamming code with `r = n - k` parity checks by one overall parity bit to `[n + 1, k]` adds exactly one check bit (`(n + 1) - k = (n - k) + 1` whenever `k <= n`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Binary Hamming vs Extended Hamming Parity-Check Extension Identity) (`0/0/0`):** exact arithmetic audit (`ff1a6d3a39c7445f`).

# Systematizing Permutations for Binary Hamming and Extended Hamming Codes: Constructive Lean 4 Universal Extended-Hamming Redundancy Identity proving extending a `[n, k]` Hamming code with `r = n - k` parity checks by one overall parity bit to `[n + 1, k]` adds exactly one check bit (`(n + 1) - k = (n - k) + 1` whenever `k <= n`)

- **Original Paper:** Frank R. Kschischang, [arXiv:2612.04713](https://arxiv.org/abs/2612.04713)
- **Date (UTC):** 2026-12-04T18:58:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff1a6d3a39c7445f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hamming_ext_pm.py`](src/verify_hamming_ext_pm.py), [`lean/HammingExtPm.lean`](lean/HammingExtPm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Frank R. Kschischang ([arXiv:2612.04713](https://arxiv.org/abs/2612.04713), *Systematizing Permutations for Binary Hamming and Extended Hamming Codes*) study Systematizing Permutations for Binary Hamming and Extended Hamming Codes.

## Our Verified Contribution

1. **Universal Extended-Hamming Redundancy Identity proving extending a `[n, k]` Hamming code with `r = n - k` parity checks by one overall parity bit to `[n + 1, k]` adds exactly one check bit (`(n + 1) - k = (n - k) + 1` whenever `k <= n`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Binary Hamming vs Extended Hamming Parity-Check Extension Identity) (Python `0/0/0`, `ff1a6d3a39c7445f`):** exact-Q/integer verification.

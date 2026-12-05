# Developments of the EVN to optimize SKA-VLBI and ngVLA synergies: Constructive Lean 4 Universal VLBI Baseline Multiplicity proving `2 <= n` cross-correlated VLBI antennas form `n * (n - 1)` ordered baseline products that are always even (`(n * (n - 1)) % 2 = 0`) and satisfy `2 ≤ n * (n - 1)`.

- **Original Paper:** M. Kadler, S. Garrington, F. Eppel et al., [arXiv:2611.41313](https://arxiv.org/abs/2611.41313)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d68b605b5ba42d51`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_evn_ska_vlbi.py`](src/verify_evn_ska_vlbi.py), [`lean/EvnSkaVlbi.lean`](lean/EvnSkaVlbi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

M. Kadler, S. Garrington, F. Eppel et al. ([arXiv:2611.41313](https://arxiv.org/abs/2611.41313), *Developments of the EVN to optimize SKA-VLBI and ngVLA synergies*) study Developments of the EVN to optimize SKA-VLBI and ngVLA synergies.

## Our Verified Contribution

1. **Universal VLBI Baseline Multiplicity proving `2 <= n` cross-correlated VLBI antennas form `n * (n - 1)` ordered baseline products that are always even (`(n * (n - 1)) % 2 = 0`) and satisfy `2 ≤ n * (n - 1)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EVN-SKA-ngVLA VLBI Interferometric Baseline-Pair Parity Identity) (Python `0/0/0`, `d68b605b5ba42d51`):** exact-Q/integer verification.

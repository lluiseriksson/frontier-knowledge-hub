# On the Complexity of Minimal CNOT Circuit Synthesis: Constructive Lean 4 Universal Split Conservation proving surviving CNOT entangling stages `gMin` and eliminated redundant permutations `1 <= gRed` summing to `gMin + gRed = gTot` satisfies `gMin < nTot` and `nTot - gMin = gRed`

- **Original Paper:** Chaoyang Qin, Jialiang Tang, Xiaohan Shan et al., [arXiv:2611.40889](https://arxiv.org/abs/2611.40889)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5c37ae8dc7b048b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_min_cnot_synth.py`](src/verify_min_cnot_synth.py), [`lean/MinCnotSynth.lean`](lean/MinCnotSynth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chaoyang Qin, Jialiang Tang, Xiaohan Shan et al. ([arXiv:2611.40889](https://arxiv.org/abs/2611.40889), *On the Complexity of Minimal CNOT Circuit Synthesis*) study On the Complexity of Minimal CNOT Circuit Synthesis.

## Our Verified Contribution

1. **Universal Split Conservation proving surviving CNOT entangling stages `gMin` and eliminated redundant permutations `1 <= gRed` summing to `gMin + gRed = gTot` satisfies `gMin < nTot` and `nTot - gMin = gRed` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Minimal CNOT Circuit-Synthesis Logical-Rank vs Gate-Depth Split) (Python `0/0/0`, `5c37ae8dc7b048b4`):** exact-Q/integer verification.

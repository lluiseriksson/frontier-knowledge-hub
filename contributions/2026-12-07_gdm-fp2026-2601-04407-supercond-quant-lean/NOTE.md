# formal-papers-2026: Superconducting Circuit Quantization via Continued Fractions (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bakr-Wopalenski), [github:google-deepmind/formal-papers-2026/2601.04407](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.04407)
- **Date (UTC):** 2026-12-07T18:03:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fed91351de148569`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_supercond_quant_cfrac.py`](src/verify_gdm_supercond_quant_cfrac.py), [`lean/GdmSupercondQuantCfrac.lean`](lean/GdmSupercondQuantCfrac.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.04407](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.04407)) formalizes Mustafa Bakr and Robin Wopalenski's exact multimode quantization of superconducting circuits in Lean 4.

## Our Verified Contribution

1. **Universal Continued-Fraction Foster Admittance Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Superconducting Boundary Admittance Audit (Python `0/0/0`, `fed91351de148569`):** exact-Q/integer verification.

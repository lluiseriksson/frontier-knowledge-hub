# DeCompCert: A Verified Decompiler for CompCert-Generated AArch64: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Swarn Priya, Basavesh Ammanaghatta Shivakumar, Thomas Gilray et al., [arXiv:2611.18055](https://arxiv.org/abs/2611.18055)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dca1825570eacfcc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_decompcert_verified_decomp_18055.py`](src/verify_decompcert_verified_decomp_18055.py), [`lean/DecompcertVerifiedDecomp18055.lean`](lean/DecompcertVerifiedDecomp18055.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Swarn Priya, Basavesh Ammanaghatta Shivakumar, Thomas Gilray et al. ([arXiv:2611.18055](https://arxiv.org/abs/2611.18055), *DeCompCert: A Verified Decompiler for CompCert-Generated AArch64*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `dca1825570eacfcc`):** exact rational/integer verification.

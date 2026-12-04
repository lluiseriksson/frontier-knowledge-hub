# PriVELA: Privacy-Preserving Vehicular Location Analytics with Secure Multi-Party Computation: Constructive Lean 4 Universal Additive 3-Share Reconstruction proving `s1 + s2 + s3 = x` determines the third share uniquely as `s3 = x - s1 - s2` over integers

- **Original Paper:** Nergiz Yuca, Nikolay Matyunin, Stefan Katzenbeisser, [arXiv:2612.04733](https://arxiv.org/abs/2612.04733)
- **Date (UTC):** 2026-12-04T18:59:02Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`82e6cc3395c194ee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_privela_mpc_loc.py`](src/verify_privela_mpc_loc.py), [`lean/PrivelaMpcLoc.lean`](lean/PrivelaMpcLoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nergiz Yuca, Nikolay Matyunin, Stefan Katzenbeisser ([arXiv:2612.04733](https://arxiv.org/abs/2612.04733), *PriVELA: Privacy-Preserving Vehicular Location Analytics with Secure Multi-Party Computation*) study PriVELA: Privacy-Preserving Vehicular Location Analytics with Secure Multi-Party Computation.

## Our Verified Contribution

1. **Universal Additive 3-Share Reconstruction proving `s1 + s2 + s3 = x` determines the third share uniquely as `s3 = x - s1 - s2` over integers (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PriVELA Three-Party Additive Secret-Sharing Reconstruction Identity) (Python `0/0/0`, `82e6cc3395c194ee`):** exact-Q/integer verification.

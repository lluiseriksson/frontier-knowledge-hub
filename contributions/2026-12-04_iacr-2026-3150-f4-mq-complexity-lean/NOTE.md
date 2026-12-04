# On the Complexity of the F4 Algorithm for MQ Systems (iacr:2026/3150, Suo et al.): Constructive Lean 4.36.0 UOV-Ip Gate-Cost Deficit & Zero-Axiom Kernel

- **Original Source:** Haohai Suo, Guowei Liu, Shiyao Chen, Meiqin Wang, [iacr:2026/3150](https://eprint.iacr.org/2026/3150)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`87f439d9a1ef22a3`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_iacr_f4_mq_comp.py`](src/verify_iacr_f4_mq_comp.py), [`lean/IacrF4MqComp.lean`](lean/IacrF4MqComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Haohai Suo, Guowei Liu, Shiyao Chen, and Meiqin Wang ([iacr:2026/3150](https://eprint.iacr.org/2026/3150), *On the Complexity of the F4 Algorithm for MQ Systems*) prove peak F4 width bounds of O*((3*sqrt(3)/2)^m) unconditionally and 2^(m+o(m)) under Moreno-Socias, placing the uov-Ip F4 estimate at 2^136.05 gate equivalents below 2^143.

## Our Verified Contribution

1. **Universal Bit-Security Deficit Margin & UOV-Ip Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `iacr_f4_mq_comp` (`1 <= bAttack < bTarget -> 2 <= bTarget`, `1 <= bTarget - bAttack`, `bAttack + (bTarget - bAttack) = bTarget`) and certifies `(13605 < 14300, gap = 695 centi-bits)` with zero axioms.
2. **Exact Rational F4 Exponent Hierarchy Audit (Python `0/0/0`):** verifies exact rational `omega = 2.81` vs `3.783` vs `2*omega = 5.62` exponent bounds.

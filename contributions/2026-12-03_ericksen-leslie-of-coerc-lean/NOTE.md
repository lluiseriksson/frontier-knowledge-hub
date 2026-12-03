# Stochastic Penalized Ericksen--Leslie System: Constructive Lean 4 Universal 3-Mode Oseen--Frank Elastic Energy Coercivity (kmin*(a^2+b^2+c^2) <= k1*a^2+k2*b^2+k3*c^2) & Zero-Axiom [] Kernel

- **Original Paper:** Jia Wu, Zhewen Feng, [arXiv:2612.03775](https://arxiv.org/abs/2612.03775)
- **Date (UTC):** 2026-12-03T15:43:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`83f54fc13b791cf7`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ericksen_leslie_of_coerc.py`](src/verify_ericksen_leslie_of_coerc.py), [`lean/EricksenLeslieOfCoerc.lean`](lean/EricksenLeslieOfCoerc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jia Wu and Zhewen Feng ([arXiv:2612.03775](https://arxiv.org/abs/2612.03775), *Maximal Strong Solutions to the Stochastic Penalized Ericksen-Leslie System in Bounded Domains*) construct maximal pathwise strong solutions for the 3D stochastic Ericksen--Leslie system with coercive Oseen--Frank elastic energy.

## Our Verified Contribution

1. **Universal 3-Mode Oseen--Frank Coercivity Theorem (`0 <= kmin <= k1, k2, k3 -> kmin*(a^2+b^2+c^2) <= k1*a^2+k2*b^2+k3*c^2 ∧ 0 <= W`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact splay/twist/bend elastic coercivity.
2. **Exact-Q `(k1=5/4, k2=3/4, k3=7/4)` Oseen--Frank Coercivity Audit (Python `0/0/0`):** certifies exact rational lower bound.

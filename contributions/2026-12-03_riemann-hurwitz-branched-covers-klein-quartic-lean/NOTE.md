# Branched Covers of the Riemann Sphere & Nonabelian Orbifold CFT: Constructive Lean 4 Universal Hyperelliptic & Cyclic Z_d Riemann-Hurwitz Laws + Zero-Axiom [] Klein Quartic PSL(2,7) Degree-168 Kernel

- **Original Paper:** Jishen Du, [arXiv:2612.04320](https://arxiv.org/abs/2612.04320)
- **Date (UTC):** 2026-12-03T11:43:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6a280ebcf3ffbc71`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_riemann_hurwitz_branched_covers.py`](src/verify_riemann_hurwitz_branched_covers.py), [`lean/RiemannHurwitzBranchedCovers.lean`](lean/RiemannHurwitzBranchedCovers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jishen Du ([arXiv:2612.04320](https://arxiv.org/abs/2612.04320), *Branched covers of Riemann sphere and some identities for twisted intertwining operators in nonabelian orbifold CFT*) derives orbifold-CFT intertwining identities via branched covers of `P^1`.

## Our Verified Contribution

1. **Universal Hyperelliptic & Cyclic `Z_d` Riemann-Hurwitz Genus Identities (`-2d + d(d-1) = (d-1)(d-2) - 2`) & Zero-Axiom `[]` Klein Quartic `PSL(2,7)` (`d = 168, g = 3`) & `S_3` Torus (`d = 6, g = 1`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively universal branched-cover genus laws and certifies the `PSL(2,7)` degree-168 Hurwitz cover with zero axioms.
2. **Hyperelliptic (`g=0..10`), 5 Galois Covers (`S_3, A_4, S_4, PSL(2,7), Z_3, Z_4`) & `n=1..8` Permutation-Orbifold Twist Weight `h_n = (c/24)(n - 1/n)` Audit (Python `0/0/0`):** certifies exact ramification partitions and conformal weights.

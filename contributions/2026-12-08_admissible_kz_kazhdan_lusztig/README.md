# KZ Connection & Kazhdan-Lusztig Correspondence at Admissible Levels (`arXiv:2612.08440`)

**Paper:** *Knizhnik--Zamolodchikov connection and a Kazhdan--Lusztig correspondence at admissible levels* (Jianqi Liu, Xingting Wang, arXiv:2612.08440).

## Verified Mathematical Content

1. **KZ Connection Flatness & Infinitesimal Braid Relations (`Theorem A`):** Exact $\mathbb{Q}$ matrix verification of $[\Omega_{ij}, \Omega_{ik} + \Omega_{jk}] = 0$ and $[\Omega_{ij}, \Omega_{kl}] = 0$ on tensor representations of $\mathfrak{sl}_2$ ($\dim V = 2, 3$, $n=3,4$) and $\mathfrak{sl}_3$ ($27$-dimensional bundle), plus Casimir minimal polynomial on $L(1)\otimes L(1)$.
2. **Kac-Kazhdan Linkage Integrality & Admissible Weights (`eq:linked-integral`, `coro:Pieri`, `Theorem B`):** Exact $\mathbb{Q}$ check of $(C_\mu - C_\lambda)/(2p) = (w(\lambda+\rho)\mid \beta) + \frac{p}{2}(\beta\mid \beta) \in \mathbb{Z}$ across $A_1, A_2, A_3$.

## Verification Artifacts

- `verify_admissible_kz_kazhdan_lusztig.py` — Pure-stdlib exact $\mathbb{Q}$ verifier (`python -W error`).
- `lean/AdmissibleKzKazhdanLusztig.lean` — 20 constructive `Init`-only Lean 4.36.0 theorems (`ALL_ZERO_BAD` axioms).

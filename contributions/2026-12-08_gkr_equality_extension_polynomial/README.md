# Cycle #2111 — GKR Multilinear Equality Extension Polynomial & Kronecker Partition (`arXiv:2612.11503`)

- **Paper:** Jianqiao Mo, Alhad Daftardar, Gaurav Kuwar, Benedikt Bünz, Brandon Reagen, *End-to-End Hardware Acceleration of GKR-Based Zero-Knowledge Proofs for Verifiable Inference*, [`arXiv:2612.11503`](https://arxiv.org/abs/2612.11503) (`cs.AR`, `cs.CR`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_gkr_equality_extension_polynomial.py`](./verify_gkr_equality_extension_polynomial.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GkrEqualityExtensionPolynomial.lean`](./lean/GkrEqualityExtensionPolynomial.lean)

## Verified Core Results
1. **Multilinear Equality Predicate (`00main.tex`):** Exact integer/rational verification of $\mathrm{eq}(b, x) = \prod_{j=1}^\mu [b_j x_j + (1 - b_j)(1 - x_j)]$ as the Boolean Kronecker delta $\delta_{b, x}$ on $\{0, 1\}^\mu$.
2. **Hypercube Partition of Unity & GKR Sumcheck Identity (`eq:arr1`, `eq:arr2`):** Exact check that $\sum_{x \in \{0,1\}^\mu} \mathrm{eq}(r, x) = 1$ even for arbitrary field/rational challenges $r \in \mathbb{Q}^\mu$, and exact sumcheck evaluation identity $\sum_{v} \widetilde{M}_{2, l}(v) \widetilde{V}_{l-1}(v)$.

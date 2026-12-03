# Degree-Two Gopakumar-Vafa Invariants of Local Curves in Arbitrary Genus: Constructive Lean 4 Universal Aspinwall-Morrison Mod-8 Integrality, Calabi-Yau Conservation & Zero-Axiom [] Local P^2/Conifold Kernel

- **Original Paper:** Yexu Xing, [arXiv:2612.03537](https://arxiv.org/abs/2612.03537)
- **Date (UTC):** 2026-12-03T10:29:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e8711574dfb2ce93`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_degree2_gv_local_curves.py`](src/verify_degree2_gv_local_curves.py), [`lean/Degree2GVLocalCurves.lean`](lean/Degree2GVLocalCurves.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yexu Xing ([arXiv:2612.03537](https://arxiv.org/abs/2612.03537), *Degree-two Gopakumar--Vafa invariants of local curves in arbitrary genus*) determines degree-two Gopakumar-Vafa invariants for Calabi-Yau local curves of arbitrary genus.

## Our Verified Contribution

1. **Universal Aspinwall-Morrison Degree-2 Mod-8 Integrality Criterion, Universal Local-Curve Calabi-Yau Euler Vanishing & Zero-Axiom `[]` Local `P^2`/Conifold Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `8*GW_{0,2} - n_{0,1} = 8*n_{0,2}`, proves `deg(L1) + deg(L2) = 2g - 2 => chi(L1 + L2) = 0` for all `(g, m)`, and certifies local `P^2` `GW_{0,2} = -45/8` and conifold `1/12, 1/240` inversion coefficients with zero axioms.
2. **Exact Aspinwall-Morrison Multi-Cover (`d=1..6`) & Resolved-Conifold Higher-Genus `(u/(2 sin(u/2)))^2` Series Inversion Audit (Python `0/0/0`):** certifies exact `g = 0..3` coefficients `[1, 1/12, 1/240, 1/6048]`.

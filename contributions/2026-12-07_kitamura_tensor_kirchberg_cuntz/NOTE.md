# Actions of tensor categories on Kirchberg algebras (arXiv:2405.18429)

- **Author:** Kan Kitamura (`math.OA`, `math.KT`, `math.QA`)
- **Pure-stdlib zero-float verifier:** [verify_kitamura_tensor_kirchberg_cuntz.py](verify_kitamura_tensor_kirchberg_cuntz.py) — `1406/1406` exact-Q checks pass (`CERT_SHA256=087999bf341de027e3f253f902356c06b37d45ebfe5609eaf037c7dc492e20f1`).
  - Verifies $\mathcal{C}(\mathfrak{sl}_2, k)$ fusion matrices and Chebyshev $S_r(x)$ multiplication (`main:3.5`), $\mathbb{Z}/2\mathbb{Z}$-graded adjoint closure explaining $d=1$ vs $d=2$, and Theorem `main:4` radical & coprime $2\mathrm{rad}(m)m/n$ arithmetic characterizing $(\mathbb{Z}/m\mathbb{Z}, \omega)$ actions on $\mathcal{O}_{n+1}$ (automorphisms vs Morita equivalences, including $n \ge pm$ and $n \ge 4m$ vanishing thresholds).
- **Lean 4.36.0 kernel:** [KitamuraTensorKirchbergCuntz.lean](lean/KitamuraTensorKirchbergCuntz.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).

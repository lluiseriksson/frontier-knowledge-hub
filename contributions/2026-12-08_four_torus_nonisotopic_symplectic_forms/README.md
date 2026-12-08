# Infinitely Many Nonisotopic Symplectic Forms on $\mathbb{T}^4$ (arXiv:2612.10462)

- **Source:** Han Lou, Shuo Zhang, *Infinitely many nonisotopic symplectic forms on the four-torus* ([arXiv:2612.10462](https://arxiv.org/abs/2612.10462))
- **Python verifier:** [verify_four_torus_nonisotopic_symplectic_forms.py](verify_four_torus_nonisotopic_symplectic_forms.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [FourTorusNonisotopicSymplecticForms.lean](lean/FourTorusNonisotopicSymplecticForms.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Constant symplectic 2-forms $\omega_a$ on $\mathbb{T}^4$ satisfy $\det(A) = \mathrm{Pf}(A)^2$ and positive cohomology square $\langle a^2, [\mathbb{T}^4]\rangle = 2\,\mathrm{Pf}(a) > 0$.
2. Compactly supported ball/solid-torus diffeomorphisms satisfy $H_c^2(\mathrm{int}\,D^4) \cong H_2(D^4) = 0$ and $H_c^2(S^1 \times \mathrm{int}\,D^3) \cong H_2(S^1 \times D^3) = 0$, preserving the cohomology class $a$ while producing countably infinitely many nonisotopic Kähler-type forms (`thm:components`, `thm:families`).
3. Finite degree-$d$ cover criterion (`thm:covers`): pullbacks $p^*\omega_a$ and $p^*(e_*h)^*\omega_a$ are isotopic iff $[h]^d = 1$ in $\pi_0\mathrm{Diff}_\partial(D^4)$, giving $2 \mid d$ for the Kang–Park–Taniguchi order-2 class.

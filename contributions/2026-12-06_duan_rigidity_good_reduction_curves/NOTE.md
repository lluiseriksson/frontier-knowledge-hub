# Non-Abelian Rigidity of Good Reduction in Families of Curves (`arXiv:2611.35923`, Cycle #1070)

- **Paper:** *Rigidity of good reduction in families of curves*, Zhefan Duan (`arXiv:2611.35923`).
- **Core Results:**
  1. **Smooth-Base Rigidity (Thm. 1.1):** Let $\mathfrak{S}$ be a smooth $p$-adic formal $\mathcal{O}_K$-scheme with generic fiber $S$, and $q: X \to S$ a smooth proper family of genus $\ge 1$ curves with semistable fibers. If some classical fiber $X_{s_0}$ has good reduction, then every classical fiber $X_s$ has good reduction.
  2. **Semistable-Base Analogue (Thm. 1.2):** Over a semistable base $\mathfrak{S}$, good reduction on one classical point in the smooth locus of every irreducible component of $\mathfrak{S}_k$ forces good reduction everywhere.
  3. **Diagonal Unipotent Detector:** Pullback along the diagonal $\Delta: X \to X \times_S X$ defines the relative unipotent $\mathbb{Z}_p$-local system $\mathbf{L}_n = q_*(\mathbf{A}_{n,X}^{\Delta,\vee})$ whose stalks compute the commutator quotient $\mathrm{HH}_0(A_n)[\frac{1}{p}]$, detecting non-smoothness via $D_5 \ne 0$ on $U(\mathfrak{g}_Y)/I^5$.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_duan_rigidity_good_reduction_curves.py`) + 20-theorem constructive Lean 4.36.0 proof (`DuanRigidityGoodReductionCurves.lean`, `0 Classical.choice`, `0 sorry`).

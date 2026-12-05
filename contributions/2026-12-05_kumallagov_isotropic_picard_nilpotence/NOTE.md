# Picard Groups & Composition Nilpotence for Finite Cellular Isotropic Spectra (arXiv:2607.18322)

- **Author:** David Kumallagov, *Picard groups and composition nilpotence for finite cellular isotropic spectra*, arXiv:2607.18322 (`math.AG`, `math.AC`, `math.AT`, `math.KT`).
- **Core Results:**
  1. **Isotropic Cellular Picard Group (`Pic ~= Z^2`):** Over a flexible field $k = k_0(t_1,t_2,\dots)$ ($\mathrm{char}\,k \neq 2$), letting $\mathbb{X}$ be the mod-$2$ isotropic sphere and $E = \mathbb{X} \wedge \mathrm{MBP}$, proves
     $$\mathrm{Pic}\bigl(\mathrm{SH}(k/k)^c_{\mathrm{cell}}\bigr) \cong \mathbb{Z}^2,$$
     so every tensor-invertible finite cellular isotropic spectrum is a unique bigraded suspension of $\mathbb{X}$.
  2. **Conservativity & Diagonal Weight Structure:** $E_{**}$ is conservative on finite cellular isotropic objects, diagonal concentration forces a finite direct sum of suspended isotropic spheres, and a bounded diagonal weight structure reconstructs exact weights and minimal complexes from $E_{**}$.
  3. **Explicit Composition Nilpotence Bound:** For every nonzero finite cellular $M$, $\ker\bigl(\mathrm{End}(M) \to \mathrm{End}(E \wedge_{\mathbb{X}} M)\bigr)$ is composition-nilpotent of exponent at most $d(M)\bigl(2L(M) - 1\bigr)$, where $L(M)$ is the diagonal width and $d(M)$ is the maximal number of distinct Tate degrees on one diagonal, yielding canonical Fitting decompositions.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_kumallagov_isotropic_picard_nilpotence.py`) checking $\mathbb{Z}^2$ bigraded sphere suspension algebra, $\mathrm{Ext}$ / $E_{**}$-weight diagonal width $L(M)$ and Tate multiplicity $d(M)$ exponent bound $d(M)(2L(M)-1)$, and upper-triangular nilpotence exponent sharpness.
  - Axiom-free Lean 4.36.0 formalization (`KumallagovIsotropicPicardNilpotence.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).

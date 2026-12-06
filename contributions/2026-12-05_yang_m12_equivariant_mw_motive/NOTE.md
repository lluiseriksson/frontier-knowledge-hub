# Equivariant Milnor–Witt Motive & Chow–Witt Ring of $\overline{\mathcal{M}}_{1,2}$ (arXiv:2605.11576)

- **Author:** Nanjun Yang (BIMSA Beijing), *The equivariant Milnor--Witt motive of $\overline{\mathcal{M}}_{1,2}$*, arXiv:2605.11576 (`math.AG`, `math.KT`).
- **Core Results:**
  1. **Geometric Splitting via Infinity Section (`Theorem 12`):** Using the canonical infinity section $\mathrm{inf} : \overline{\mathcal{M}}_{1,1} \to \overline{\mathcal{M}}_{1,2}$, proves in $\widetilde{\mathrm{DM}}(k)$ ($\mathrm{char}(k)=0$) that $\mathbb{Z}(\overline{\mathcal{M}}_{1,2} \setminus \mathrm{inf}) \to \mathbb{Z}(\overline{\mathcal{M}}_{1,2}) \to \mathbb{Z}(\overline{\mathcal{M}}_{1,1})$ is an isomorphism and decomposes
     $$\mathbb{Z}(\overline{\mathcal{M}}_{1,2}) \cong \mathbb{Z}(\overline{\mathcal{M}}_{1,1}) \oplus \mathrm{Th}_{\overline{\mathcal{M}}_{1,1}}(\mathcal{O}(-1))$$
     as Milnor–Witt motives (retaining full Hopf $\eta$ quadratic structure where mapping-cone methods tangle).
  2. **Explicit $\mathrm{GW}(k)$-Algebra Presentation of $\widetilde{\mathrm{CH}}^*(\overline{\mathcal{M}}_{1,2})$ (`Theorem ringex`):** Combines the motive splitting with Lorenzo–Mantovani's presentation of $\widetilde{\mathrm{CH}}^*(\overline{\mathcal{M}}_{1,1})$ to give an explicit finite presentation of $\widetilde{\mathrm{CH}}^*(\overline{\mathcal{M}}_{1,2})$ over $\mathrm{GW}(k)$ generated in degrees $1$ ($TH, V, H'$) and $2$ ($T^2, T'$) modulo $17$ explicit $\mathrm{GW}(k)/I(k)$ relations including $24 T^2 = 0$, $h V = 0$, $V^2 = 0$, and $12 T^2 TH = V T^2$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_yang_m12_equivariant_mw_motive.py`) validating exact graded ideal homogeneity of all $17$ relations in $\mathbb{N}$-graded algebra $\mathrm{GW}(k)[TH, V, T^2, T', H']$ ($\deg 1, 1, 2, 2, 1$), quadratic rank / signature specializations ($\mathbb{Z}$ rank augmentation vs $\mathrm{sign}$ mod-$24$ / $12$ torsion compatibility on $\mathbb{R}$ and $\mathbb{C}$), and Thom shift cohomological degree formulas.
  - Axiom-free Lean 4.36.0 formalization (`YangM12EquivariantMwMotive.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).

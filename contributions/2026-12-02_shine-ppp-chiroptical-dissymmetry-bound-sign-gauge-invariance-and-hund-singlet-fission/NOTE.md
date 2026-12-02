# SHINE-PPP Excited-State Learning: Universal Chiroptical Dissymmetry Bound $|g_{\mathrm{abs}}| \le 2$, Sign-Gauge Invariance, Bounded $\tanh$ Positivity, and PPP-CIS Hund Energetics

## Original Author Attribution & Provenance

- **Source paper:** J. Diego Castro-Miyashiro, Lavanya Sankaranarayanan, Archit Gupta, Ismael A. Elayan & J. Terence Blaskovits, *"Learning to SHINE: Semiempirical Hamiltonians Informed by Machine-Learned Neighborhood Environments for Excited States"*, [arXiv:2611.38322](https://arxiv.org/abs/2611.38322) (2026).
- **Original authors' core contributions (strictly credited to Castro-Miyashiro et al.):**
  - The SHINE-PPP framework coupling frozen MACE equivariant representations, $\mathrm{SE}(3)$-invariant query–key and pair-axis descriptors, KAN readouts, and bounded $\tanh$ corrections to the Pariser–Parr–Pople Hamiltonian (eqs. 5, 10) trained through RHF+CIS on FORMED scaffolds (Table 1) with normalized joint optical–spin loss (eq. 18).

## Our Formally Verified Exact Algebraic & Physical Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Universal 3D Chiroptical Dissymmetry Bound $|g_{\mathrm{abs}}| \le 2$ (`chiroptical_dissymmetry_bound_le_2`):**
   Proved via the exact 3D Lagrange + AM–GM vector identity
   $$(\|\boldsymbol{\mu}\|^2 + \|\widetilde{\mathbf{m}}\|^2)^2 - 4(\boldsymbol{\mu}\cdot\widetilde{\mathbf{m}})^2 = (\|\boldsymbol{\mu}\|^2 - \|\widetilde{\mathbf{m}}\|^2)^2 + 4\|\boldsymbol{\mu}\times\widetilde{\mathbf{m}}\|^2 \ge 0,$$
   certifying $|g_{\mathrm{abs}}| \le 2$ unconditionally with equality **iff** $\boldsymbol{\mu} = \pm\widetilde{\mathbf{m}}$.
2. **Exact Wavefunction Sign-Gauge Invariance (`wavefunction_sign_gauge_invariance`):**
   Certified invariance of $R_{\mathrm{eq}}$, $|g_{\mathrm{abs}}|$, and dipole norms/cosines under global sign reversal $\psi \mapsto -\psi$.
3. **Bounded $\tanh$ Positivity Preservation, Splits & Joint-Loss Normalization (`bounded_tanh_positivity_preservation`, `shine_splits_loss_and_rounding_exact`):**
   Proved $0 < p^* < 2 p^0$ for all $p^0 > 0$ and $\tanh \in (-1, 1)$, exact FORMED population sums (`4,608` favorable, `17,961` broad), exact unit sum of joint loss weights, and exact 3D rounding-sphere bound $(3\sqrt{3}\times 5\times 10^{-5})^2 = 675\times 10^{-10}$.
4. **Two-Orbital PPP-CIS Hund Gap & Singlet-Fission Exoergicity (`ppp_cis_hund_and_singlet_fission`):**
   Certified $\Delta E_{\mathrm{ST}} = 2 K_{ia} \ge 0$ and $\Delta E(\mathrm{S}_1) \ge 2\Delta E(\mathrm{T}_1) \iff \Delta E_{\mathrm{ST}} \ge \Delta E(\mathrm{T}_1)$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_shine_ppp_chiroptical_sharp.py`](src/verify_shine_ppp_chiroptical_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 7f48ac07d2c53077`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/ShinePPPChiropticalSharp.lean`](lean/ShinePPPChiropticalSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).

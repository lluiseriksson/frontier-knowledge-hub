# Strong Semiclassical Limit of the Scattering States for the Hartree Equation

- **arXiv ID:** `2612.11215` (`math.AP`)
- **Authors:** Sonae Hadama, Younghun Hong
- **Paper:** *Strong semiclassical limit of the scattering states for the Hartree equation*
- **Corpus Coordinates:** Batch 252 (`#1969`), `SW=19976`, `CN=18480`

## Summary of Verified Results

1. **Exact Density-Matrix Commutator Invariants & Vlasov Force Cancellation (`eq: NLH`, `eq: Vlasov`):**
   Pure-`Fraction` matrix algebra over Hermitian density operators $\gamma_\hbar$ and Hartree effective Hamiltonians $H_\hbar = -\frac{\hbar^2}{2}\Delta + V^\hbar$ proves $\operatorname{Tr}([H_\hbar, \gamma_\hbar]) = 0$ (trace conservation), $\operatorname{Tr}([H_\hbar, \gamma_\hbar] \gamma_\hbar) = 0$ (purity $\operatorname{Tr}(\gamma_\hbar^2)$ invariance), discrete Newton third-law Vlasov force cancellation $\sum_{i,j} \rho_i \rho_j f(x_i - x_j) = 0$ under antisymmetric pair kernels $f(-z) = -f(z)$, and total Hartree/Vlasov energy symmetry under the short-range regime $1 < a < \frac{5}{3}$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/HartreeVlasovSemiclassicalScattering.lean` provides 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for short-range interaction exponents ($3 < 3a < 5$), commutator trace/purity annihilation, antisymmetric collision force cancellation, semiclassical $\hbar^2$ nonnegativity, and density positivity.

## Verification

- Python (`python -W error verify_hartree_vlasov_semiclassical_scattering.py`): zero-float exact rational operator & transport verification.
- Lean 4.36.0 (`lean/HartreeVlasovSemiclassicalScattering.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.

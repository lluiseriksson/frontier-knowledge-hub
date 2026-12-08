# Void-Driven Conductivity Degradation via Differentiable Electro-Thermo-Mechanical Model Updating

- **arXiv ID:** `2612.11018` (`math.NA`)
- **Authors:** Rui Barreira, Nils Koltzenburg, Selcuk Mentese, Robin Wieland, Uwe Kramer, Aathuran Rajeswaran, Bekim Berisha
- **Paper:** *Identifying Void-Driven Conductivity Degradation via Differentiable Electro-Thermo-Mechanical Model Updating*
- **Corpus Coordinates:** Batch 252 (`#1966`), `SW=19973`, `CN=18477`

## Summary of Verified Results

1. **Additive Strain Decomposition & Exact Gurson-Tvergaard-Needleman (GTN) Yield Surface (`eq:gtn_yield`, `eq:hockett_sherby`):**
   Pure-`Fraction` verification confirms additive incremental strain $\Delta\varepsilon = \Delta\varepsilon^{\mathrm{e}} + \Delta\varepsilon^{\mathrm{p}} + \alpha\Delta T$, exact GTN quadratic collapse $\Phi(\sigma_{\mathrm{eq}}, 0, f) = (\sigma_{\mathrm{eq}}/\sigma_y)^2 - (1 - q_1 f)^2$ when $q_3 = q_1^2$ and $\sigma_h = 0$, Hockett-Sherby flow-stress monotonicity between $c_2$ and $c_1$, and void-fraction conductivity degradation scaling.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/VoidConductivityThermoMech.lean` proves 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for incremental additive strain decompositions, GTN void softening polynomials, stress-tensor symmetry, thermal strain shifts, and frame-indifferent trace conservation.

## Verification

- Python (`python -W error verify_void_conductivity_thermo_mech.py`): zero-float exact rational continuum-mechanics verification.
- Lean 4.36.0 (`lean/VoidConductivityThermoMech.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.

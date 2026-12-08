# Inter- and Intraday MILP Batch Scheduling for Outpatient Chemotherapy

- **arXiv ID:** `2612.11068` (`math.OC`)
- **Authors:** J. C. A. Faasse, J. T. van Essen, U. J. Corredoira, P. Veenstra, M. Mulder, S. F. Petit
- **Paper:** *General model and batch scheduling approach for inter- and intraday scheduling of outpatient chemotherapy appointments*
- **Corpus Coordinates:** Batch 252 (`#1967`), `SW=19974`, `CN=18478`

## Summary of Verified Results

1. **Exact Inter-/Intraday Chemotherapy MILP Constraints & Big-$M$ Tightness (`appendix_MILP.tex`):**
   Pure-`Fraction` / integer combinatorial checks verify binary job-completion linking $z_{q_i} = z_{q_j}$, big-$M$ inter-job cycle separation bounds $\Delta d_{ij}^- - M(2 - z_{q_i} - z_{q_j}) \le \delta_j - \delta_i \le \Delta d_{ij}^+ + M(2 - z_{q_i} - z_{q_j})$ collapsing tightly when both jobs schedule ($z = 1$), exact treatment span $\alpha_q = \max \delta_j - \min \delta_i$, and nurse-block / chair-capacity overload slack monotonicity.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/OutpatientChemoMilpScheduling.lean` formalizes 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for big-$M$ binary activation, precedence window intervals, nonnegativity of scheduling slack variables, objective weight linearity, and capacity conservation.

## Verification

- Python (`python -W error verify_outpatient_chemo_milp_scheduling.py`): zero-float exact rational & combinatorial MILP feasibility verification.
- Lean 4.36.0 (`lean/OutpatientChemoMilpScheduling.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.

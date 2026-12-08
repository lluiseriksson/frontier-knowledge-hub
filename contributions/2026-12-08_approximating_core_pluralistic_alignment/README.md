# Approximating the Core: Algorithms, Hardness, and Applications to Pluralistic Alignment

- **arXiv ID:** `2612.10875` (`cs.GT`)
- **Authors:** Soumyajit Pyne, Paritosh Verma
- **Paper:** *Approximating the Core: Algorithms, Hardness, and Applications to Pluralistic Alignment*
- **Corpus Coordinates:** Batch 252 (`#1968`), `SW=19975`, `CN=18479`

## Summary of Verified Results

1. **Exact Nash Social Welfare 1-Core KKT Certificate & Incremental $\alpha$-Core Step Laws (`thm:nash-inc`, `eq:param`):**
   Pure-`Fraction` verification across divisible public-good simplex allocations $x \in \Delta_m$ confirms exact first-order Proportional-Fairness / Nash optimality $\sum_{i \in [n]} \frac{u_i(y)}{u_i(x^*)} \le n$ preventing any coalition $S \subseteq [n]$ from achieving $u_i(y_S) > \frac{n}{|S|} u_i(x^*)$ simultaneously for all $i \in S$, alongside exact verification of the Pyne–Verma parameters $\eta = \frac{1}{16n}$, $h = \frac{1-\eta}{n}$, utility gap thresholds $\frac{\eta}{2m}$, and $\alpha \approx \frac{e}{e-1}$ brackets.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/ApproximatingCorePluralisticAlignment.lean` proves 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for Foley core coalition sizes, step-size parameter positivity ($16n - 1 > 0$), multiplicative $\alpha$-core blocking gaps, simplex nonnegativity, and Nash efficiency monotonicity.

## Verification

- Python (`python -W error verify_approximating_core_pluralistic_alignment.py`): zero-float exact rational game-theoretic core verification.
- Lean 4.36.0 (`lean/ApproximatingCorePluralisticAlignment.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.

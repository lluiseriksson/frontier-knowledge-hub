# Ultra-High-Rate qLDPC Codes with Static Qubits

- **arXiv ID:** `2612.11514` (`quant-ph`)
- **Authors:** Laura Pecorari, Guido Pupillo
- **Paper:** *Ultra-high-rate qLDPC codes with static qubits*
- **Corpus Coordinates:** Batch 255 (`#1980`), `SW=19987`, `CN=18491`

## Summary of Verified Results

1. **Exact Bivariate-Bicycle Group-Algebra CSS Commutativity & Rate Bounds (`eq:HXHZ`–`eq:ncz`):**
   Pure-`Fraction` / $\mathbb{F}_2$-linear-algebra verification over polynomial rings $\mathbb{F}_2[x, y] / (x^\ell - 1, y^m - 1)$ confirms exact bivariate-bicycle block commuting $A B = B A \pmod 2$, CSS stabilizer orthogonality $H_X H_Z^\top = A B + B A = 0 \pmod 2$ (`H_X = [A | B]`, `H_Z = [B^T | A^T]`), exact $\mathbb{F}_2$ logical dimension $k = n - \operatorname{rank}(H_X) - \operatorname{rank}(H_Z)$, check-parity weight $w$, and CZ count $N_{\mathrm{CZ}} = 2 J m w$.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/BivariateBicycleQldpcCss.lean` proves 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for `mod 2` bivariate-bicycle symmetry, CSS double-contribution cancellation `(a*b + a*b) % 2 = 0`, CZ gate multiplicity, logical qubit conservation, and encoding rate ratios.

## Verification

- Python (`python -W error verify_bivariate_bicycle_qldpc_css.py`): zero-float exact $\mathbb{F}_2$ polynomial & CSS code verification.
- Lean 4.36.0 (`lean/BivariateBicycleQldpcCss.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.

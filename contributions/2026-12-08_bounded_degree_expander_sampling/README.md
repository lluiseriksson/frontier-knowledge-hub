# Research Pack: arXiv:2612.10999 (`BoundedDegreeExpanderSampling`)

- **Paper:** `arXiv:2612.10999` (`cs.DC`)
- **Title:** Extracting Bounded-Degree Expanders from Dense Irregular Hosts with Near-Uniform Sampling
- **Authors:** Antonio Cruciani
- **Sweep / Cycle:** `SW=19941` / `Cycle #1934` / `OPP-2026-12-08-19971`

## Summary of Exact-Q & Constructive Lean Content
We formalize the probabilistic-combinatorial inequalities underpinning bounded-degree expander extraction from irregular dense host graphs: Maclaurin's elementary symmetric mean inequality $E_k(a_1, \dots, a_m) \le E_1(a_1, \dots, a_m)^k$ (`lem:maclaurin`), subset-Chernoff negative-correlation expectations $\sum_{i=1}^m r_i = m \mu$ and complement tail slack, McDiarmid's bounded-differences quadratic sensitivity denominator $\sum_{i=1}^k c_i^2 > 0$, and conductance / Cheeger edge-expansion degree margins in pure-stdlib `Fraction` Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_bounded_degree_expander_sampling.py` — Pure-stdlib zero-float exact rational verifier.
- `lean/BoundedDegreeExpanderSampling.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.

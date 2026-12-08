# Sweep #19261 — Explicit Locally Finite Limit Subvarieties O_{p,n} rtimes S(V) of Exponent p^2 (`arXiv:2612.11108`, Cycle #1699)

- **Date:** 2026-12-08
- **Paper:** *Explicit limit varieties of groups of exponent p^2*, `arXiv:2612.11108` (`Group Theory, Varieties of Groups & Exterior Algebras (math.GR)`)
- **Contribution:** [#17870 — `contributions/2026-12-08_limit_variety_exponent_p_squared/NOTE.md`](../contributions/2026-12-08_limit_variety_exponent_p_squared/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19291` | **Lemma ID:** `LEM-2026-12-08-333317058`
- **Verification:** **CLEAN PASS** — python -W error verify_limit_variety_exponent_p_squared.py -> CHECKS=32/32, OVERALL: ALL PASS; lean -DwarningAsError=true LimitVarietyExponentPSquared.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `163d9fa332c6c4d3645c6004b207e69fe13c9e963b89724691b80dcea5453274`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact F_p (p=3,5) verification of class-2 acting group S(V) = V oplus Lambda^2 V: associativity, exponent p, commutator [(a,c),(b,d)] = (0, a ^ b), and |S(F_3^2)| = 27 = 3^{2+1}
Exact Grassmann multiplication verification over F_p^3 and F_p^4 confirming X(c)X(d) = X(c+d) and alternating top_n(a_1 ^ X(sum c)) functional used for normal defining relations N_I
Formalized 2-form wedge antisymmetry/bilinearity, Heisenberg associativity, svLogOrder binomial parity, and odd-prime inverse-2 congruences across 20 Lean 4.36.0 theorems

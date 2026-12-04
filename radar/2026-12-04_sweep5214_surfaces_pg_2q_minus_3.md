# Sweep #5214 — Minimal Surfaces with p_g = 2q - 3 (q >= 6) (`arXiv:2612.04806`, Cycle #403)

- **Date:** 2026-12-04
- **Paper:** *Algebraic surfaces of general type with p_g = 2q - 3*, `arXiv:2612.04806` (`math.AG`)
- **Contribution:** [#5069 — `contributions/2026-12-04_surfaces_pg_2q_minus_3/NOTE.md`](../contributions/2026-12-04_surfaces_pg_2q_minus_3/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5239` | **Lemma ID:** `LEM-2026-12-04-333315763`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `c64be3f3bd4fe98be0b856dab1998a7f5deda87632c9d8faea07f624d0af3500`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified symbolically in Q[H,K,e,c2U] that c(R)=((1+H)c(Omega^1(H)))^(-1) expands to c1(R)=-K-3H, c2(R)=K^2+4KH+6H^2-e and reproduces eq-surface-conormal across n=4..12.
Verified rank-2 discriminant twist invariance and exact polynomial equality of eq-final-identity with b-2 = 6(n-1)(n-4)/(n(n+1)) > 0 for n>=6.
Verified Gr(2,6) deg=14 < 16 and Gr(2,7) deg=42 < 125 threefold exclusions, K_S^2=8*chi Noether invariants for q=6..12, and 20 constructive Lean 4.36.0 theorems (0 Classical.choice).

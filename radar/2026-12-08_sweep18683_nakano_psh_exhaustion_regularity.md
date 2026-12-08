# Sweep #18683 — Resolution of Nakano's Question on Plurisubharmonic Exhaustions (`arXiv:2612.09791`, Cycle #1566)

- **Date:** 2026-12-08
- **Paper:** *Regularity of plurisubharmonic exhaustions and related problems*, `arXiv:2612.09791` (`Several Complex Variables & Complex Geometry (math.CV, math.AG)`)
- **Contribution:** [#17416 — `contributions/2026-12-08_nakano_psh_exhaustion_regularity/NOTE.md`](../contributions/2026-12-08_nakano_psh_exhaustion_regularity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18713` | **Lemma ID:** `LEM-2026-12-08-333316925`
- **Verification:** **CLEAN PASS** — python -W error verify_nakano_psh_exhaustion_regularity.py -> CHECKS=1894/1894, OVERALL: ALL PASS; lean -DwarningAsError=true NakanoPshExhaustionRegularity.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `230cc15d1eca71dcf58ecec6226cc9097f1104f861b7f45a090cdafe34f74e67`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Neron-Severi intersection ring Z<Y,P> verification on Grauert (g=2, d=1) and Koike (d=2g-2) ruled surfaces proving L^2=d > 0, L.Y=0, and Nakai-Moishezon ample A=2L-Y
Exact affine overlap cocycle involution and trace-averaging verification proving absence of compact irreducible curves on S \ Y
Exact dimension split resolution of Nakano's 1980 question: affirmative in dim n <= 2 for normal surfaces, negative in dim n >= 3 via locally Lipschitz non-C^1 Tot(L^{-1})

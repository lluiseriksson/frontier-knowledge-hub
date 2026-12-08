# Sweep #18674 — Data-Driven Output-Feedback Cooperative Output Regulation via ADP (`arXiv:2612.09202`, Cycle #1557)

- **Date:** 2026-12-08
- **Paper:** *Data-Driven Output-Based Cooperative Output Regulation for Unknown Linear Systems*, `arXiv:2612.09202` (`Systems & Control Theory / Data-Driven Multi-Agent Output Regulation (eess.SY, math.OC)`)
- **Contribution:** [#17407 — `contributions/2026-12-08_cooperative_output_regulation_adp/NOTE.md`](../contributions/2026-12-08_cooperative_output_regulation_adp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18704` | **Lemma ID:** `LEM-2026-12-08-333316916`
- **Verification:** **CLEAN PASS** — python -W error verify_cooperative_output_regulation_adp.py -> CHECKS=50/50, OVERALL: ALL PASS; lean -DwarningAsError=true CooperativeOutputRegulationAdp.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `98e47ab41790369a20a307511d2130617a4506f4f0f5d34986467f15e6997645`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Faddeev-LeVerrier adjoint resolvent identity (sI - A + LC)*adj(sI - A + LC) = Lambda(s)I grounding gain-free companion observer auxiliary systems
Exact controllability verification (det = +/- 1) of known auxiliary input matrix pair (A_comp, b) eliminating unknown-B regression parameters across PI/VI
Exact Francis-Huang minimal internal-model Sylvester zero-lemma ZS = G1*Z + G2*V => V = 0 and Kronecker vecv(b)^T vecs(P) = |b|_P^2 reduction

# Sweep #15761 — Lower Envelope of the Graph Grothendieck Constant (`arXiv:2612.07715`, Cycle #1314)

- **Date:** 2026-12-07
- **Paper:** *The lower envelope of the graph Grothendieck constant*, `arXiv:2612.07715` (`math.CO`)
- **Contribution:** [#14739 — `contributions/2026-12-07_wu_yang_graph_grothendieck_envelope/NOTE.md`](../contributions/2026-12-07_wu_yang_graph_grothendieck_envelope/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15791` | **Lemma ID:** `LEM-2026-12-07-333316673`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`18/18` exact-Q checks, SHA-256 `f4473ece...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `f4473ece`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 18 exact rational checks covering K_{2,2} Hadamard cut=2 vs SDP, average-degree transfer bounds, and Pythagorean unit-vector tables Q_0, R, Q(z).
Confirmed positive-marginal preservation across convex perturbations (1-z)Q_0 + zR for lem:two.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving exhaustive 16-sign cut bounds on K_{2,2}, sign-flip anti-symmetry, and exact table marginals.

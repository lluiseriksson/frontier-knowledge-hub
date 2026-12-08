# Closed-Walk Criteria for Equations and Inequalities on Graphs (`arXiv:2612.11522`)

Pure-stdlib exact Bellman–Ford / closed-walk obstruction verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of difference-constraint solvability on graphs (arXiv:2612.11522):

- Exact constructive verification of Theorem `thm:translations`: mixed `>=, =, <=` graph constraint systems admit a rational potential iff no directed closed walk has strictly positive weight.
- Monotone convex-fiber transport preservation across rational intervals (`thm:residues`).

## Files
- `verify_closed_walk_criteria_graphs.py` — pure-stdlib exact bidirectional potential & walk verifier.
- `lean/ClosedWalkCriteriaGraphs.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).

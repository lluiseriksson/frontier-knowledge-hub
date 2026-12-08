# Research Pack: arXiv:2612.11111 (`CyclicNestedSequentsGrzegorczyk`)

- **Paper:** `arXiv:2612.11111` (`cs.LO`)
- **Title:** Unraveling Loops, Recognizing Cycles: Cyclic Nested Sequents for (Intuitionistic) Grzegorczyk Logic
- **Authors:** Tim S. Lyon
- **Sweep / Cycle:** `SW=19935` / `Cycle #1928` / `OPP-2026-12-08-19965`

## Summary of Exact-Q & Constructive Lean Content
We formalize the structural persistence and cyclic path-recognition invariants of Tim S. Lyon's nested sequent calculus for intuitionistic Grzegorczyk logic (`lem:persistence-structure` and `lem:progress-path`): monotone inclusion of nested sequent vertex sets $V_S \subseteq V_{S'}$ and edge relations $\mathrm{chd}_S \subseteq \mathrm{chd}_{S'}$ upward along derivations, polarity-preserving input context monotonicity $L_S(i)^{\mathrm{in}} \subseteq L_{S'}(i)^{\mathrm{in}}$, finite-vocabulary Pigeonhole cycle recognition bounds on proof branches, and infinite-path extraction from cyclic derivations in pure-stdlib exact combinatorial Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_cyclic_nested_sequents_grzegorczyk.py` — Pure-stdlib exact combinatorial/graph verifier.
- `lean/CyclicNestedSequentsGrzegorczyk.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.

# Research Pack: arXiv:2612.10929 (`DeclarativeBagSemanticsNoGo`)

- **Paper:** `arXiv:2612.10929` (`cs.DB`)
- **Title:** Can Bag Semantics Be Declarative?
- **Authors:** Leonid Libkin
- **Sweep / Cycle:** `SW=19953` / `Cycle #1946` / `OPP-2026-12-08-19983`

## Summary of Exact-Q & Constructive Lean Content
We formalize the algebraic semiring, lattice, and counterexample identities behind Leonid Libkin's impossibility theorems for declarative Tarskian and De Morgan bag semantics of relational queries (`no-boolean`, `no-join-intersection`, `no-boolean-trc`): the multiset identity $a = \min(a, b) + (a \dot{-} b)$, lattice absorption $\min(a, b) + \max(a, b) = a + b$, explicit failure of additive bag-union distributivity over bag intersection $\min(a, b + c) < \min(a, b) + \min(a, c)$ for positive multiplicities (preventing joint consistency of Tarskian negation, intersection, and bag union), and failure of Cartesian join distributivity over bag intersection vs idempotence $\min(a, a) = a$ in pure-stdlib exact `Nat`/multiset Python and 20 constructive `Init`-only Lean 4.36.0 theorems.

## Files
- `verify_declarative_bag_semantics_nogo.py` — Pure-stdlib exact multiset-algebra verifier.
- `lean/DeclarativeBagSemanticsNoGo.lean` — 20 constructive `Init`-only theorems verified under `-DwarningAsError=true` with `AuditAxioms`.

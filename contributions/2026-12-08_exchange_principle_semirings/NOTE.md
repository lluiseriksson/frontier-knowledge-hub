# On the Exchange Principle for Semirings (`arXiv:2612.11527`)

- **Cycle:** `#1792` | **Contrib:** `#18303` | **Sweep:** `#19799`
- **Opportunity ID:** `OPP-2026-12-08-19829`
- **Domain:** `Rings, Semirings & Lattice Algebra (math.RA)`
- **Python Verifier (`-W error`):** [`verify_exchange_principle_semirings.py`](./verify_exchange_principle_semirings.py) — `CHECKS=319`, `OVERALL: ALL PASS`, `CERT_SHA256=62620ce6da646e2bea3a77e9682a00f2a9984b8235319c3c8b19476b4be19c6d`
- **Lean 4.36.0 Module:** [`lean/ExchangePrincipleSemirings.lean`](./lean/ExchangePrincipleSemirings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves ideal-exchange equivalence on semirings and demirings with local units via join-semilattice semirings S_vee(L), pentagon N_5/diamond M_3 obstructions, and prime-ideal criteria.

- Verified semiring axioms for S_vee(L) on finite chains and lifted M_3 lattices, N_5 non-modularity, M_3 modularity without distributivity, and prime/completely-prime ideals over Z/6Z
- Formalized 20 Init-only Lean 4.36.0 theorems for semiring join associativity/idempotency, modular inequalities, and prime product closure in Z/6Z (ALL_ZERO_BAD)

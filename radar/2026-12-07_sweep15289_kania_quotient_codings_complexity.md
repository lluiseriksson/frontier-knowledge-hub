# Sweep #15289 — Quotient Codings and C*-Algebra Borel Complexity (`arXiv:2604.15843`, Cycle #1287)

- **Date:** 2026-12-07
- **Paper:** *Quotient codings and the descriptive complexity of algebraic and analytic structures*, `arXiv:2604.15843` (`math.LO`)
- **Contribution:** [#14291 — `contributions/2026-12-07_kania_quotient_codings_complexity/NOTE.md`](../contributions/2026-12-07_kania_quotient_codings_complexity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15319` | **Lemma ID:** `LEM-2026-12-07-333316646`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`143/143` exact checks, SHA-256 `9e3c5481...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `9e3c5481`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed exact 16x16 Pauli tensor generators U_0..U_3, V_0..V_3 in M_{16}(Z) and checked all involution, anticommutation, and tensor commutation laws.
Verified by exact rational RREF that all 16 support masks x in {0,1}^4 yield quotient dimension 4^r and commutativity holds iff r=0.
Formalized 20 zero-axiom Lean 4.36.0 theorems for 4x4 CAR generators, 16-element trace orthogonality matrix, and Hilbert-Schmidt commutator norms.

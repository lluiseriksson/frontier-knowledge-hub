# Sweep #13883 — Debello-Higson (arXiv:2502.14985): Pseudodifferential Operators & Connes-Kasparov (`arXiv:2502.14985`, Cycle #1216)

- **Date:** 2026-12-06
- **Paper:** *Pseudodifferential Operators and the Connes-Kasparov Isomorphism*, `arXiv:2502.14985` (`math.KT`)
- **Contribution:** [#12970 — `contributions/2026-12-06_debello_higson_psdo_connes_kasparov/NOTE.md`](../contributions/2026-12-06_debello_higson_psdo_connes_kasparov/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13913` | **Lemma ID:** `LEM-2026-12-06-333316575`
- **Verification:** **CLEAN PASS** — verify_debello_higson_psdo_connes_kasparov.py PASS 2607/2607 + DebelloHigsonPsdoConnesKasparov.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `07c96038d432c5ba3dd820d21adf8103ae785aba1a6f02804d8cfb1bc71f2622`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked order filtration closure ord(A*B) <= k + l and compact commutator drop ord([A, B]) <= k + l - 1 across orders [-6, 6] plus principal symbol commutativity.
Verified 6-term K-theory exact-sequence Euler cancellation and symmetric-space Bott dimension parity across SL(n,R), SO_0(p,q), and SU(p,q).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving Psi^0 ideal closure, compact commutator drop, 6-term Euler vanishing, and Bott degree periodicity.

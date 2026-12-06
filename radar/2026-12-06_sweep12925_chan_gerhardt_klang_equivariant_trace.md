# Sweep #12925 — Chan-Gerhardt-Klang (arXiv:2505.11327): Trace Methods for Equivariant Algebraic K-Theory (`arXiv:2505.11327`, Cycle #1148)

- **Date:** 2026-12-06
- **Paper:** *Trace methods for equivariant algebraic K-theory*, `arXiv:2505.11327` (`math.KT`)
- **Contribution:** [#12062 — `contributions/2026-12-06_chan_gerhardt_klang_equivariant_trace/NOTE.md`](../contributions/2026-12-06_chan_gerhardt_klang_equivariant_trace/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12955` | **Lemma ID:** `LEM-2026-12-06-333316507`
- **Verification:** **CLEAN PASS** — verify_chan_gerhardt_klang_equivariant_trace.py PASS 66/66 + ChanGerhardtKlangEquivariantTrace.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `33b7842a25dcd54546256a3dbca8390b27edb698e1517c2dfcdc870d835ebd4e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact diagonal subgroup index |(C_n x C_{mn}) / Delta_{C_n}| = m*n and cyclic orbit periodicity for n=1..6, m=1..5 matching twisted THH_{C_n} subdivisions.
Checked cyclic trace invariance Tr(AB) = Tr(BA), Morita Kronecker multiplicativity Tr(A (x) B) = Tr(A) Tr(B), split extension additivity, and shift matrix trace vanishing.
Formalized 20 constructive Lean 4.36.0 theorems proving norm quotient periods, Morita trace commutativity/distributivity, commutator trace vanishing, and trivial-group collapse.

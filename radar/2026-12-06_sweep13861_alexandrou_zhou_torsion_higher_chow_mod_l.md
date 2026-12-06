# Sweep #13861 — Alexandrou-Zhou (arXiv:2503.20004): Infinite Torsion Higher Chow Cycles Modulo \ell (`arXiv:2503.20004`, Cycle #1194)

- **Date:** 2026-12-06
- **Paper:** *Torsion higher Chow cycles modulo \ell*, `arXiv:2503.20004` (`math.AG`)
- **Contribution:** [#12948 — `contributions/2026-12-06_alexandrou_zhou_torsion_higher_chow_mod_l/NOTE.md`](../contributions/2026-12-06_alexandrou_zhou_torsion_higher_chow_mod_l/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13891` | **Lemma ID:** `LEM-2026-12-06-333316553`
- **Verification:** **CLEAN PASS** — verify_alexandrou_zhou_torsion_higher_chow_mod_l.py PASS 1296/1296 + AlexandrouZhouTorsionChow.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `cd40066df2d452d893b222a83c366b2fe91285e4227c43a6be639f73b5d1664c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked optimality of the infinite mod-n higher Chow torsion range p+3 <= c <= d-1 (d >= p+4) against the Merkurjev-Suslin / Beilinson-Lichtenbaum finiteness ceiling at c = p+2.
Verified exact Suslin-Voevodsky involutive bidegree identity q = 2c - p <=> p = 2c - q and exterior product shift (2,3) + (c, q) => (c+2, p+1) plus P^m bundle twist bounds.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving morphic/Chow involution, surface shift step p -> p+1, unique codimension c = p+3 at minimal dimension d = p+4, and projective bundle band membership.

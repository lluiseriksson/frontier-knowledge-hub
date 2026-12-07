# Sweep #14818 — SL2 Orbit Lattices & Frobenius Numbers (`arXiv:2611.23579`, Cycle #1261)

- **Date:** 2026-12-07
- **Paper:** *Irreducible SL_2(R)-Action on projective k-Lattices and Frobenius Numbers*, `arXiv:2611.23579` (`math.NT`)
- **Contribution:** [#13855 — `contributions/2026-12-07_bersudsky_kim_lim_frobenius_lattices/NOTE.md`](../contributions/2026-12-07_bersudsky_kim_lim_frobenius_lattices/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14848` | **Lemma ID:** `LEM-2026-12-07-333316620`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`76/76` checks, Ong-Ponomarenko & SL_2(Z) Sym^n orbits, SHA-256 `d6cf3248...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `d6cf3248`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Ong-Ponomarenko Frobenius numbers against Dijkstra residue solver for 32 geometric-sequence instances (n=1..4).
Certified Sym^n(Z^2) SL_2-homomorphism, det=1, invariant Hankel bilinear form (n=1..5), and exact unimodular Z-basis Gram covolume cov(L_v)^2 = ||v||^2 for SL_2(Z) orbits.
Formalized 20 zero-axiom Lean 4.36.0 theorems covering Sylvester F(a,b)=ab-a-b, scaled Ong-Ponomarenko instances (F(8,12,18,27)=49, F(9,15,25)=71), and SL_2 determinants.

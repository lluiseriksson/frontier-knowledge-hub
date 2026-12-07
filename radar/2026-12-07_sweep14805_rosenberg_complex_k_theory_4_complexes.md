# Sweep #14805 — Rosenberg (arXiv:2409.16557): Explicit Ring Presentation of K^0(X) for 4-Complexes (`arXiv:2409.16557`, Cycle #1248)

- **Date:** 2026-12-07
- **Paper:** *Complex K-theory of 4-complexes*, `arXiv:2409.16557` (`math.KT`)
- **Contribution:** [#13842 — `contributions/2026-12-07_rosenberg_complex_k_theory_4_complexes/NOTE.md`](../contributions/2026-12-07_rosenberg_complex_k_theory_4_complexes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14835` | **Lemma ID:** `LEM-2026-12-07-333316607`
- **Verification:** **CLEAN PASS** — verify_rosenberg_complex_k_theory_4_complexes.py PASS 976/976 + RosenbergComplexK4Complexes.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `65717db6b7ec6518d95c7478a70007053af300f951aa16a372d9665c4be05d4e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified associativity, commutativity, distributivity, and all 7 defining relations of Theorem thm:KfromH across H^2, H^4 in {Z, Z/2, Z/4} with zero float arithmetic.
Recovered exact RP^4 extension example: u = [L_1] - 1 has additive order 4 (2u = [V_1]-2 != 0, 4u = 0) and multiplicative relation u^2 = -2u despite 2-torsion H^even(RP^4; Z).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems encoding the full ring structure, Hirzebruch cross-cocycle (a.r*b.x)*(b.r*a.x), all 7 K^0(X) relations, and RP^4 torsion identities.

# Sweep #9773 — Morita-Invariant Higher Index Pairing on Proper Etale Groupoids (`arXiv:2611.11982`, Cycle #666)

- **Date:** 2026-12-05
- **Paper:** *An invariant higher index pairing under Morita equivalence for proper etale groupoids*, `arXiv:2611.11982` (`Noncommutative Geometry & Index Theory / Proper Etale Groupoids`)
- **Contribution:** [#9389 — `contributions/2026-12-05_morita_groupoid_index_pairing/NOTE.md`](../contributions/2026-12-05_morita_groupoid_index_pairing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9803` | **Lemma ID:** `LEM-2026-12-05-333316025`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_morita_groupoid_index_pairing.py`, `-W error`, 260 exact cyclotomic/orbit-stabilizer checks, sha256 `b37bc0a15dfb118531e5ef964c532bba04e362f3a2ddf11f9f62c19d46504aa4`) + Lean 4.36.0 (`MoritaGroupoidIndexPairing.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `b37bc0a15dfb118531e5ef964c532bba04e362f3a2ddf11f9f62c19d46504aa4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Morita-invariant index pairing (`Theorem CD6` & `Corollary CD7`): while higher indices lie in presentation-dependent `K_0(C*(G))` groups, pushing forward isotropy cyclic classes `HP_•(C_c^∞(G_y^y))` via exponential neighborhoods `G_V ~ U x G_y^y` and extension-by-zero `ε_G` yields a numerical pairing invariant under essential equivalences.
Orientation-preserving sector parity (`§2`): for any finite-order arrow `l`, nonreal conjugate pairs and positive-determinant `(-1)`-eigenspaces enforce `dim (E^l)_x == rk(E) (mod 2)`.
Inertia groupoid elliptic reduction (`Lemma Elliptic`): hyperbolic parts vanish in periodic cyclic homology (`HP(Z_∞) = 0`) for proper groupoids, isolating elliptic conjugacy sectors `B_{(g)} x G ~ M^g x Z_g`.
Atiyah distribution index recovery (`Section 5`): for isolated fixed points `{x_i}` with isotropy `H`, summing `<ε(f_i)_![c], ch(D)>` equals `sum_{g in <l>_H} ind_g(D)` computed by Ponge-Wang/Atiyah-Bott local curvature characters.

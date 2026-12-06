# Sweep #10904 — Relative K_2(F_p[G], (G_tilde)) ~= (Z/p)^r & Direct-Sum Splitting of K_2(Z[G]/(|G|Gamma cap pZ[G])) (`arXiv:2602.14112`, Cycle #907)

- **Date:** 2026-12-06
- **Paper:** *One Decomposition of K_2-Group for Certain Quotients over Z[G] with G a Finite Abelian p-Group*, `arXiv:2602.14112` (`Milnor/Quillen K_2-Groups of Integral Group Rings, Kahler Differentials & Excision`)
- **Contribution:** [#10355 — `contributions/2026-12-06_zhang_k2_quotients_zg/NOTE.md`](../contributions/2026-12-06_zhang_k2_quotients_zg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10934` | **Lemma ID:** `LEM-2026-12-06-333316266`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_zhang_k2_quotients_zg.py`, `-W error`, 110 exact finite abelian p-group ring norm-square-zero and Cartesian excision checks, sha256 `f5f3efcfaf99d264fa92311a75e828edadf20ff8ee6f340e22773a4a0c8f2f23`) + Lean 4.36.0 (`ZhangK2QuotientsZg.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f5f3efcfaf99d264fa92311a75e828edadf20ff8ee6f340e22773a4a0c8f2f23`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Relative K_2 via Kahler differentials (Lemma K2FpG, Abstract): establishes K_2(F_p[G], (G_tilde)) ~= (Z/p)^r for all finite abelian p-groups with |G| > 2.
- Excision direct-sum decomposition (Theorem main-thm1, Proposition excision): proves K_2(Z[G]/(|G|Gamma cap pZ[G])) splits as K_2(Z[G]/|G|Gamma) oplus K_2(F_p[G], (G_tilde)) for r > 1.

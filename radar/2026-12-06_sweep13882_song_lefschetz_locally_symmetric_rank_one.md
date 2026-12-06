# Sweep #13882 — Song (arXiv:2502.16100): Lefschetz Formula for Real Rank-One Locally Symmetric Spaces (`arXiv:2502.16100`, Cycle #1215)

- **Date:** 2026-12-06
- **Paper:** *Lefschetz formula for locally symmetric spaces: the real rank one case*, `arXiv:2502.16100` (`math.KT`)
- **Contribution:** [#12969 — `contributions/2026-12-06_song_lefschetz_locally_symmetric_rank_one/NOTE.md`](../contributions/2026-12-06_song_lefschetz_locally_symmetric_rank_one/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13912` | **Lemma ID:** `LEM-2026-12-06-333316574`
- **Verification:** **CLEAN PASS** — verify_song_lefschetz_locally_symmetric_rank_one.py PASS 35/35 + SongLefschetzLocallySymmetricRankOne.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `6969cadee49c7cdf1d72b376886154250c5a5777eee16a63270ae06868bbfe42`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked real rank-1 spinor dimension splitting 2^(m-1) + 2^(m-1) = 2^m across 1 <= m <= 9 (including F_4(-20) dim=16) and balanced multiplicity index cancellation.
Verified strict compact-root Casimir regularity shifts and 8-term Hecke invariant trace partition C+E+H+R+U+Wt+It+J across rational test eigenvalues.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving half-spin doubling, Dirac index linearity/sign-flip, heat-kernel t-invariance, and 8-term trace additivity.

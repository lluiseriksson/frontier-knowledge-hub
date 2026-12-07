# Sweep #16704 — 17 Excluded Minors for Pseudo-Orientable Ribbon Graphs (PO) (`arXiv:2612.07362`, Cycle #1367)

- **Date:** 2026-12-07
- **Paper:** *Excluded Minors for Pseudo-Orientable Ribbon Graphs*, `arXiv:2612.07362` (`math.CO`)
- **Contribution:** [#15627 — `contributions/2026-12-07_pseudo_orientable_excluded_minors/NOTE.md`](../contributions/2026-12-07_pseudo_orientable_excluded_minors/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16734` | **Lemma ID:** `LEM-2026-12-07-333316726`
- **Verification:** **CLEAN PASS** — 175/175 exact 17-minor defect d(G)=4, 1-edge deletion & F_2^n prefix D(w) checks pass (SHA-256 `2114cef3f1e09a0e332b66652deb2a439238896257fdf56023e3d907e45b1658`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively checked all 17 ordinary excluded minors in Appendix app:catalog: every minor attains exact minimum flag-coloring defect d(G) = 4 while every 1-edge deletion drops to d(G-e) <= 2 (in PO).
- Verified Theorem thm:prefix (t not in D(w)) and Lemma lem:critical (t' in D(w') on all 1-edge deletions) across all 7 single-vertex excluded bouquets.
- Verified vertex-switching defect invariance d(G^v) = 4 on multi-vertex catalog members plus 20 zero-axiom constructive Lean 4.36.0 theorems.

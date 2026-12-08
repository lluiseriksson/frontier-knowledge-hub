# Sweep #19267 — Distance Spectral Thresholds & Equitable Quotients for Matching-k-Covers (`arXiv:2612.10618`, Cycle #1705)

- **Date:** 2026-12-08
- **Paper:** *Distance spectral radii for the existence of matching-k-covers in graphs and bipartite graphs*, `arXiv:2612.10618` (`Spectral Graph Theory & Combinatorial Optimization (math.CO)`)
- **Contribution:** [#17876 — `contributions/2026-12-08_matching_k_cover_distance_spectrum/NOTE.md`](../contributions/2026-12-08_matching_k_cover_distance_spectrum/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19297` | **Lemma ID:** `LEM-2026-12-08-333317064`
- **Verification:** **CLEAN PASS** — python -W error verify_matching_k_cover_distance_spectrum.py -> CHECKS=46/46, OVERALL: ALL PASS; lean -DwarningAsError=true MatchingKCoverDistanceSpectrum.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `23673d73f3e4d076190dd0c37f2fea59366c45a17e88c73fbfa03b1aad0e2eff`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational characteristic polynomial verification of distance quotient matrices M_pi (Lemma 2.4) for extremal non-matching-k-cover graphs K_1 vee ((k+1)K_1 U K_{n-k-2}) and K_2 vee 5K_1 / K_2 vee 7K_1
Exact check of balanced bipartite threshold K_{k+1,1} nabla K_{n-k-1,n-1} (Theorem 1.4), Ait Ferhat Tutte/Hall criterion |S| <= k |N_G(S)| (Lemma 2.1), and Wiener index Rayleigh bound mu(G) >= 2 W(G)/n (Lemma 2.3)
Formalized equitable quotient trace-determinant discriminant, bipartite order parity, Wiener Rayleigh numerator bounds, and Hall-type neighborhood inequalities across 20 Lean 4.36.0 theorems

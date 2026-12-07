# Sweep #17177 — Finite Simple Groups by Order and Gruenberg-Kegel Graph (`arXiv:2612.06488`, Cycle #1395)

- **Date:** 2026-12-07
- **Paper:** *On characterization of finite simple groups by order and Gruenberg-Kegel graph*, `arXiv:2612.06488` (`math.GR`)
- **Contribution:** [#16065 — `contributions/2026-12-07_gruenberg_kegel_finite_simple_groups/NOTE.md`](../contributions/2026-12-07_gruenberg_kegel_finite_simple_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17207` | **Lemma ID:** `LEM-2026-12-07-333316754`
- **Verification:** **CLEAN PASS** — 120/120 exact Zsigmondy primitive-prime, nonsquare sandwich & PSL2(13)/G2(3) checks pass (SHA-256 `4e0f3a453cb041a91523d61a29417eb2ae6caec2294d0b20f85306c478ec075f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact polynomial factorizations and non-square sandwich bounds of Lemma Nonsquares (a), (b), (c) across odd q in [3, 49].
- Verified Zsigmondy primitive prime divisors R_m(q) (identifying (2,6) and Mersenne m=2 exceptions), Fermat congruence r = i*k + 1 (Lemma DND), and Lemma GL1 inclusions R_{mk}(q) <= R_m(q^k).
- Verified 3-component Gruenberg-Kegel prime-graph disjointness for PSL_2(p) (p >= 13, p = 1 mod 4) and exact order/prime-graph comparison of PSL_2(13) (1092) and G_2(3) (4245696), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

# Sweep #17667 — Pentagon Supersaturation in Linear Triple Systems (`arXiv:2612.07047`, Cycle #1440)

- **Date:** 2026-12-07
- **Paper:** *Pentagon supersaturation beyond the Mubayi-Solymosi bound*, `arXiv:2612.07047` (`math.CO`)
- **Contribution:** [#16520 — `contributions/2026-12-07_pentagon_supersaturation_linear_triples/NOTE.md`](../contributions/2026-12-07_pentagon_supersaturation_linear_triples/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17697` | **Lemma ID:** `LEM-2026-12-07-333316799`
- **Verification:** **CLEAN PASS** — 20/20 Lean 4.36.0 zero-axiom theorems + exact Z/sZ linear triple system & rooted pruning verifier (SHA-256 `a5ba0252d6cd27bdf4d57fdf359a9cd48371502a33a8459f54ccacf0f151400c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Disproved the conjectured tight Theta(m^6/n^7) order for loose pentagons in linear triple systems across n^{3/2} << m << n^2, proving F(n,m)/(m^6/n^7) -> infinity.
Proved rooted auxiliary graph P4-homomorphism bound sum_v hom(P4, K_v) <= 40 N5(H) with degree-64 pruning error <= 2nd + 128 n^2.
Constructed explicit generalized-hexagon blowups attaining N5(H) <= C (m/n)^5 R^{-3/5} exp(C sqrt(log R)) for n^{3/2} <= m <= n^2/100.

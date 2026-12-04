# Sweep #5183 — Multi-Wave Bottleneck Transportation & Price of Decoupling (6,400 Milestone) (`arXiv:2612.05064`, Cycle #372)

- **Date:** 2026-12-04
- **Paper:** *When Waves Compete: Complexity and the Price of Decoupling in Multi-Wave Bottleneck Transportation*, `arXiv:2612.05064` (`cs.DS / math.OC`)
- **Contribution:** [#5037 — `contributions/2026-12-04_mwbt_decoupling/NOTE.md`](../contributions/2026-12-04_mwbt_decoupling/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5208` | **Lemma ID:** `LEM-2026-12-04-333315732`
- **Verification:** **CLEAN PASS** — python -W error verify_mwbt_decoupling.py (OVERALL: ALL PASS, ZERO floats; 28 Alg-1 vs cold-oracle checks, 5x48 UNHRD benchmark K=2,3,4,6,10 common/readiness, 80 G(K,L) + K=3 integrality gap) + Lean 4.36.0 (20/20 theorems, 0 sorry, 0 warnings, 0 Classical.choice). (SHA-256 `4e07755743337b215f571542bb241756ae39905fcebbb3777ad8ab02b40eee87`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact integer Dinic Alg-1 (lem:F2 + lem:F1) agrees 28/28 with independent cold-start Feasibility Oracle (lem:FO) and reproduces all 5x48 UNHRD Sub-Saharan Africa optima: (20,24,28,36,53) common times & (44,48,52,60,77) +24h readiness.
Price of decoupling G(K,L) (80 pairs + G(10,1000)=1009 vs 9999), faster/exclusive wave-1 links, Set Cover / IS reductions, and exhaustive K=3 4x4 integrality gap (OPT_int=7 vs half-integral 6) verified in exact Z/Q + 20 Lean 4.36.0 theorems [6,400/6,400 milestone].

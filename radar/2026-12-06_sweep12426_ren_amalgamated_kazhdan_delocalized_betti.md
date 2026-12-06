# Sweep #12426 — Ren (arXiv:2507.05787): Higher Kazhdan Projections & Delocalized l^2-Betti for Amalgamated Products (`arXiv:2507.05787`, Cycle #1094)

- **Date:** 2026-12-06
- **Paper:** *Higher Kazhdan projections and delocalized l^2-Betti numbers for an amalgamated product group*, `arXiv:2507.05787` (`math.KT`)
- **Contribution:** [#11630 — `contributions/2026-12-06_ren_amalgamated_kazhdan_delocalized_betti/NOTE.md`](../contributions/2026-12-06_ren_amalgamated_kazhdan_delocalized_betti/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12456` | **Lemma ID:** `LEM-2026-12-06-333316453`
- **Verification:** **CLEAN PASS** — 70 zero-float exact-Q/Z checks pass (SHA-256 `f8c1fb40026b19ab921c801b3f0b8840850e2a58c72b203d0d543755e32dd765`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact cyclic-group averaging projection matrices and amalgamated Euler balance 1/d - 1/m - 1/n = -chi(G) across proper divisors d.
Confirmed exact SL(2,Z) = Z_4 *_{Z_2} Z_6 delocalized l^2-Betti trace table (1/12, -1/4, -1/6) sums to -1 and pushes forward 2-to-1 onto PSL(2,Z).
Formalized 20 constructive Lean 4.36.0 theorems checking SL(2,Z)/PSL(2,Z) trace fiber sums and amalgamated Euler denominators.

# Sweep #5157 — Counting Octic D_8-Extensions Containing Q(i) (`arXiv:2612.04705`, Cycle #346)

- **Date:** 2026-12-04
- **Paper:** *Counting Octic D_8-Extensions Containing Q(i)*, `arXiv:2612.04705` (`math.NT`)
- **Contribution:** [#5011 — `contributions/2026-12-04_octic_d8_fields_qi/NOTE.md`](../contributions/2026-12-04_octic_d8_fields_qi/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5182` | **Lemma ID:** `LEM-2026-12-04-333315706`
- **Verification:** **CLEAN PASS** — pure-stdlib zero-float group/local-lifting/Gaussian/Prop.3.3/Tamagawa verifier OVERALL: ALL PASS (SHA-256 `94a2897d5e6edfd2e57271ac876f532ca44077cc6a7252d26f170f47d0b5924d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Degree-8 Representation, Automorphisms & 4-to-16 Correspondence (`Lemma lem:index_8`, `Lemma lem:4-to-16 correspondence`):** Verified the full multiplication table of $D_8 < S_8$, all 16 Malle indices (`a(D_8) = 3`, minimal class `M = {b, a^2b, a^4b, a^6b}` generating `T = D_4^{(1)}`), `|Aut(D_8)| = 32`, `|Aut(D_8, T)| = 16`, `|Aut(D_8, <b>)| = 4`, and flagged a minor TeX typo on line 219 (`(28)(37)(34)` instead of `(28)(37)(46)`).
2. **Central Embedding & Gaussian Character Sum (`Thm thm:solutions_to_embedding_problem`, `Lem lem:p_over_p_bar`, `Lem lem:quad_sym_at(1+i)`, `Prop prop:embedding-soluble-or-not`):** Exhaustively checked all 64 tame local lifting pairs (`p = 1, 3 (4)` and `p = inf`), `372` Gaussian pairs for `Lem lem:p_over_p_bar`, exact squares `{1, 7}` in `(Z[i]/(4+4i))^x` (conductor `(4+4i)`), and `216` exact `Fraction` indicator identities `1(delta, alpha)`.
3. **Loughran-Santens Leading Constant & Tamagawa Measure (`Props prop:Br_M, prop:tamagawa_infty, prop:tamagawa_2`, `Thm thm:leading_constant`):** Verified `|Z^1(R, T)| = 4` (`tau_inf = 1/2`), `H^1(C_2, T_hat) = 1`, exact subgroup weights `(2, 1, 1/2, 1/2)` across `D_8, D_4^{(2)}, V_4, C_2`, and the exact `Q(2^{-1/3})` identity matching `2^{-8/3} + 2^{-13/3} + 7 * 2^{-6}` and `2c(Q, T) = (1/2) prod c_p`.

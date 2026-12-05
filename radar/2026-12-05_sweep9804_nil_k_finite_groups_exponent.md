# Sweep #9804 — Uniform Finite Exponent Bounds for Nil K-Groups of Finite Groups (`arXiv:2609.13908`, Cycle #697)

- **Date:** 2026-12-05
- **Paper:** *The Nil K-groups of finite groups*, `arXiv:2609.13908` (`Algebraic K-Theory & Group Rings / Trace Methods`)
- **Contribution:** [#9420 — `contributions/2026-12-05_nil_k_finite_groups_exponent/NOTE.md`](../contributions/2026-12-05_nil_k_finite_groups_exponent/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9834` | **Lemma ID:** `LEM-2026-12-05-333316056`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_nil_k_finite_groups_exponent.py`, `-W error`, 116 exact Sylow/exponent/Bass-Heller-Swan/squarefree checks, sha256 `e2505fd30123a6d442069dd4f6b161a55483269020b7eb9af2d66e0df6d224c9`) + Lean 4.36.0 (`NilKFiniteGroupsExponent.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e2505fd30123a6d442069dd4f6b161a55483269020b7eb9af2d66e0df6d224c9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Finite exponent & rigid infinite sum (`Thms ZresultIntro, thm:Countable, cor2_Intro`): proves `NK_n(Z[G]) ~= oplus_infty H` has finite exponent dividing a power of `|G|`, forcing `K_n(Z[Gamma]) ~= Lambda (+) (oplus_infty T)` for every virtually cyclic group `Gamma`.
Explicit cyclic & general Sylow bounds (`Thms thm:general, pcyclicIntro, thmexpo`): shows `p^{(n+3)m + 4}` annihilates `NK_n(R[C_{p^m}])` whenever `p >= 3 + n/2` (`a(p, n) = 0`), and `Prod e(G_p)^{n+3}|G_p|p^{a(p,n)+3}` annihilates `NK_n(R[G])`.
Sylow & square-free verification: `verify_nil_k_finite_groups_exponent.py` validates cyclic vs general gap `m - 1 >= 0`, Sylow annihilator divisibility, and square-free group ring order checks (`116` checks).

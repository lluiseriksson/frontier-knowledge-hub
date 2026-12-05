# Sweep #6503 — Almost Groupoid Associated to Symmetric Group S_n (`arXiv:2611.40704`, Cycle #471)

- **Date:** 2026-12-05
- **Paper:** *On almost groupoid associated to symmetric group Sn*, `arXiv:2611.40704` (`math.GR / math.RA`)
- **Contribution:** [#6290 — `contributions/2026-12-05_almost_groupoid_sn/NOTE.md`](../contributions/2026-12-05_almost_groupoid_sn/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6528` | **Lemma ID:** `LEM-2026-12-05-333315831`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `99b8ec94806dbd45ab9409c31461650b1bf84909455b101398a2745d050b2b6e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Parsed and verified all 144 cells of M x S_3 (72 defined, 72 undefined) and 36 cells of M x A_3 directly against permutation composition, catching 3 source TeX typos (lines 222, 224, 296).
Verified all (AG1)-(AG3) axioms, Prop 2.1, Cor 2.2, and cyclic orders <g_1>=3, <g_9>=2 across 1,728 triples of M x S_3 plus 110,592 triples of M x S_4 (normal M x V_4 < M x A_4 < M x S_4) and M x S_5 (order 240).
Constructed inductive Perm3 & AG = Bool x Perm3 type in Lean 4.36.0, proving all 20 algebraic & normality theorems with zero Classical.choice and zero Quot.sound.

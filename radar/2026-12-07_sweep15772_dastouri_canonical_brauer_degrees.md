# Sweep #15772 — Canonical Character Degrees in SL_2(3) and N rtimes Q_8 (`arXiv:2612.06490`, Cycle #1325)

- **Date:** 2026-12-07
- **Paper:** *Canonical and Brauer character degrees relative to normal subgroups*, `arXiv:2612.06490` (`math.GR`)
- **Contribution:** [#14750 — `contributions/2026-12-07_dastouri_canonical_brauer_degrees/NOTE.md`](../contributions/2026-12-07_dastouri_canonical_brauer_degrees/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15802` | **Lemma ID:** `LEM-2026-12-07-333316684`
- **Verification:** **CLEAN PASS** — 40/40 exact SL_2(3) and Fong order-216 group construction and character-orbit checks pass (SHA-256 `2fa9f5864900ff115b5d120752c87e43051429b224408efa02fec0986dc9af9b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Constructed SL_2(3) (ex:sl23, order 24) and verified normal Hall 2-subgroup Q_8 = G', single C_3-orbit of size 3, cd={2,3}, E_2(Q_8)={1,2}, E_2(Q_8')={2}.
- Constructed N rtimes Q_8 (ex:fong, order 216) via extraspecial order-27 exp-3 Heisenberg N, verified sharp transitivity on 8 nonprincipal linear chars, and canonical odd-part drop {1,3} -> {3}.
- Verified cor:odd, prop:hall-drop, and lem:gcd on both non-M_pi/Fong counterexamples.

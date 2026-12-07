# Sweep #17187 — James-Hopf Invariant & Brunerie -2 (`arXiv:2612.07924`, Cycle #1405)

- **Date:** 2026-12-07
- **Paper:** *The James--Hopf Invariant in Univalent Foundations: Or How Brunerie's Number Is -2, Yet Again*, `arXiv:2612.07924` (`math.AT, cs.LO`)
- **Contribution:** [#16075 — `contributions/2026-12-07_brunerie_james_hopf/NOTE.md`](../contributions/2026-12-07_brunerie_james_hopf/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17217` | **Lemma ID:** `LEM-2026-12-07-333316764`
- **Verification:** **CLEAN PASS** — verify_brunerie_james_hopf.py verified Cartan word concatenation over 36 pairs, lattice commutator/Hopf area ratio = -2, and pi_4(S^3) ~= Z/2Z with zero floats (SHA-256 `79e8e36d6467724c7b241b466625eabc028e436ac153ae5031c131ed5488f3bd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Proved discrete Cartan formula `h(u ++ v) = h(u) + h(v) + deg(u) * deg(v)` and triangular word count `2 * h([1]^n) = n * (n - 1)` in constructive zero-axiom Lean 4.36.0.
- Verified exact Shoelace areas of normalized tori lattice loops: Whitehead commutator area `+1` vs Hopf triangle `-1/2` gives Brunerie number `-2`.
- Verified `|phi([i_2, i_2])| = 2` under both integer automorphisms of `Z` and quotient `pi_4(S^3) ~= Z/2Z`.

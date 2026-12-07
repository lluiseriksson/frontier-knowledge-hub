# Sweep #16727 — Morse Height and Shallow Pairs on Lefschetz Complexes (`arXiv:2612.07313`, Cycle #1390)

- **Date:** 2026-12-07
- **Paper:** *How far is a complex from admitting a perfect discrete Morse function?*, `arXiv:2612.07313` (`math.AT/cs.CG`)
- **Contribution:** [#15650 — `contributions/2026-12-07_discrete_morse_height_lefschetz/NOTE.md`](../contributions/2026-12-07_discrete_morse_height_lefschetz/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16757` | **Lemma ID:** `LEM-2026-12-07-333316749`
- **Verification:** **CLEAN PASS** — 23/23 exact Lefschetz cancellation d^2=0, Betti & shallow-layer height checks pass (SHA-256 `c98d2e23c23a7c423099c4eaaa42e6278e1b58017b0f018092f163c90d98335e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified elementary Lefschetz cancellations kappa'(x,y) = kappa(x,y) - kappa(s,t)^(-1) kappa(s,y) kappa(x,t) (def:cancellation) preserve d^2 = 0 and exact rational Betti numbers.
- Verified shallow-pair layers proc:layers and forward/reverse cancellation commutativity (lem:two-pairs, thm:morse-complex) on the hollow tetrahedron S^2 (height 1, Betti (1,0,1)) and double-edge 2-complex (1,0,0).
- Proved 20 zero-axiom constructive Lean 4.36.0 theorems for Euler characteristic invariance under 0-1 and 1-2 cancellations, cell-count drops, and Morse height bounds.

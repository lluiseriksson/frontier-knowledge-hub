# Sweep #12928 — Lemann (arXiv:2505.08676): Scissors Congruence of the Line & Volume Regulator (`arXiv:2505.08676`, Cycle #1151)

- **Date:** 2026-12-06
- **Paper:** *Scissors Congruence of the Line and the Regulator*, `arXiv:2505.08676` (`math.KT`)
- **Contribution:** [#12065 — `contributions/2026-12-06_lemann_scissors_congruence_line_regulator/NOTE.md`](../contributions/2026-12-06_lemann_scissors_congruence_line_regulator/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12958` | **Lemma ID:** `LEM-2026-12-06-333316510`
- **Verification:** **CLEAN PASS** — verify_lemann_scissors_congruence_line_regulator.py PASS 139/139 + LemannScissorsRegulator.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `a0f14449707510054e05005af7b32d6ff018434e45f282f09f4566b925e9a755`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact commutativity of circle-rotation interval exchange maps and determinant volume regulator alternation det(swap) = -det and det(dup) = 0.
Confirmed exact vanishing of the simplicial bar-complex boundary d=0 on S_3-antisymmetrized 3-torus chains over rationally independent rotations.
Formalized 20 constructive Lean 4.36.0 theorems proving 2x2 regulator antisymmetry, elementary column-addition invariance, bar differential vanishing, and IET cut-rejoin conservation.

# Sweep #12472 — Kaledin (arXiv:2505.17286): On 2-Categories of Extensions in Derived Categories (`arXiv:2505.17286`, Cycle #1140)

- **Date:** 2026-12-06
- **Paper:** *On 2-categories of extensions*, `arXiv:2505.17286` (`math.AG`)
- **Contribution:** [#11677 — `contributions/2026-12-06_kaledin_2categories_extensions/NOTE.md`](../contributions/2026-12-06_kaledin_2categories_extensions/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12502` | **Lemma ID:** `LEM-2026-12-06-333316499`
- **Verification:** **CLEAN PASS** — 16 zero-float Yoneda Ext^2 splice & Baer sum exactness checks pass (SHA-256 `d9683ab4f8f3b96be56b4a6c367b6c7aef177249cbb6ba813985963e24cd273d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact 4-term Yoneda Ext^2 sequence matrices (X*iota=0, pi*X=0) over Q[x]/(x^2) and quiver k A_3 with relation x_21*x_32 = 0.
Checked Baer sum pullback-pushout middle-term dimension conservation dim E_Baer = dim A + dim B and alternating Euler invariants.
Formalized 20 constructive Lean 4.36.0 theorems proving short-exact and Yoneda 2-extension Euler vanishing, splice gluing, Baer conservation, and heart truncation orthogonality.

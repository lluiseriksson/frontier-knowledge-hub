# Sweep #16710 — Multi-Selection Nonobligatory Pandora: PTAS & Structural Separation (`arXiv:2612.07825`, Cycle #1373)

- **Date:** 2026-12-07
- **Paper:** *Multi-Selection Pandora's Problem with Nonobligatory Inspection: A PTAS and a Structural Separation*, `arXiv:2612.07825` (`cs.GT/cs.DS`)
- **Contribution:** [#15633 — `contributions/2026-12-07_multi_selection_pandora_noi/NOTE.md`](../contributions/2026-12-07_multi_selection_pandora_noi/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16740` | **Lemma ID:** `LEM-2026-12-07-333316732`
- **Verification:** **CLEAN PASS** — 1023/1023 exact Fraction greedy-match, g-monotone & 2-PNOI stochastic DP checks pass (SHA-256 `d0e3d1dcc7a1c608034a8e15b8f74e7b4ff9de84b917976b5ac40ec8817882f7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively checked Lemma lem:greedy-match excess identity sum(tilde_alpha - alpha) = sum(Y_(j) - alpha_{k+1-j})^+ across k=1..6 and m=1..6.
- Verified Lemma lem:g-monotone Lipschitz sensitivity 0 <= g(alpha, a) - g(alpha', a) <= alpha'_k - alpha_k.
- Built an exact Fraction memoized DP solver for 2-PNOI witnessing adaptive inspection/closed-claim branching (OPT(0,0)=47/4) and strict prefix separation plus 20 zero-axiom constructive Lean 4.36.0 theorems.

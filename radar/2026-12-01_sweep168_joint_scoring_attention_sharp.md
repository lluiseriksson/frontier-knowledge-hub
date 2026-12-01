# Radar Sweep #168 — `arXiv:2611.41843` (Hudson, Sosis, Petrov: Joint Scoring Attention — Repairs & 2×–4× Tighter Penalties)

- **Date:** 2026-12-01
- **Paper:** Rubi Hudson, Baram Sosis & Artem Petrov, *"Decision-Relevant Predictions: Attention Management with Joint Scoring Rules"* (`arXiv:2611.41843`, `cs.GT / cs.AI`)
- **Opportunity ID:** `OPP-2026-12-01-192`
- **Contribution:** `#167` (`contributions/2026-12-01_joint_scoring_attention_sharp/`)

## Key Findings & Breakthroughs
1. **5-Partition Counterexample Refuting Lines 480 & 488 of Theorem 3.4 + Complete Dichotomy Repair:** Explicitly refuted both proof steps (`u2(jump Pi^*) = 3/5 >> 1/20 = u2(refine Pi_B)` and `u1(Pi_A) = 12/5 >> 3/10 = u1(Pi^*)`) and proved the exact repaired threshold condition $S(\Pi_i) \ge S(\Pi^*)$.
2. **Exact Minimal Penalty Characterization (`2×` & `4×` Reductions):** Proved exact necessary & sufficient thresholds for Theorem 3.2 (`b>0, a>b, C>a`, cutting `C=4 -> 2` on `(0,1)`) and Theorem 3.3 (`c>0, b>c, a-b+c>0, P_reb>c, P_fail>a`, optimal integer `(2,2,1; 1,2)` cutting penalty swing `12 -> 3`, **`4.0×` tighter**), verified via exhaustive 3-turn backward induction.
3. **Theorem 3.7 `8 / 0` Division-by-Zero Counterexample & Bregman Repair:** Exhibited tie-induced `8 / 0` failure of $\alpha(P^i, P^j)$ on Line 318 and repaired the guard via $p^1_{\tilde a} \ne p^2_{\tilde a}$ with sharp numerator `M = 4` (for `C = 2`).

## Verification Artifacts
- Zero-float verifier: `contributions/2026-12-01_joint_scoring_attention_sharp/src/verify_joint_scoring_attention_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `74d0b26d80cc0a97d39674d0e1be6a976a49d20ce9de48dc2aaf981149846878`)
- Lean 4.36.0 proof: `contributions/2026-12-01_joint_scoring_attention_sharp/lean/JointScoringAttentionSharp.lean` (`8/8` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1/8` 0-axiom, `2.08s` — **513/513 unbroken streak!**)

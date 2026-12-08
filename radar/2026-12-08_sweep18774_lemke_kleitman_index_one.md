# Sweep #18774 — Confirmation of 1989 Lemke-Kleitman Conjecture I_1(p)=p & Composite p^4 Classification (`arXiv:2612.10840`, Cycle #1657)

- **Date:** 2026-12-08
- **Paper:** *An index-one property of integers*, `arXiv:2612.10840` (`Additive Number Theory, Zero-Sum Sequences & Prime-Power Residues (math.NT, math.CO)`)
- **Contribution:** [#17507 — `contributions/2026-12-08_lemke_kleitman_index_one/NOTE.md`](../contributions/2026-12-08_lemke_kleitman_index_one/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18804` | **Lemma ID:** `LEM-2026-12-08-333317016`
- **Verification:** **CLEAN PASS** — python -W error verify_lemke_kleitman_index_one.py -> CHECKS=340/340, OVERALL: ALL PASS; lean -DwarningAsError=true LemkeKleitmanIndexOne.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `a0dca1f0a89ee66a152b1bba5a0590e34f0f64594b87587cf6c4942bed105225`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive unit-multiplier DP verification of I_1(p) = p across all 56 multiset cases for p=5, all non-rectifiable L_1(7)=5 cases (Theorem half), and (p-1) generator sharpness
Constructive Kneser sumset interval coverage checks for Lemma lem:padding ([kv, kv+v-1] and h-term [dW, (h-d)W]) alongside exact rational Farey neighbor checks (ez + dy = p)
Constructive Lean 4.36.0 formalization of Theorem th:classification thresholds p^4+p^2 vs p^4+((p+3)/2)p^2, p=2 GLPPW cutoff 20 <= 22, and Savchev-Chen L_1 gap

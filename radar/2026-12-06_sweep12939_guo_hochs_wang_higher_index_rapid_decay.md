# Sweep #12939 — Guo-Hochs-Wang (arXiv:2505.02498): Higher Index & Rapidly Decaying Kernels (`arXiv:2505.02498`, Cycle #1162)

- **Date:** 2026-12-06
- **Paper:** *A higher index and rapidly decaying kernels*, `arXiv:2505.02498` (`math.KT`)
- **Contribution:** [#12076 — `contributions/2026-12-06_guo_hochs_wang_higher_index_rapid_decay/NOTE.md`](../contributions/2026-12-06_guo_hochs_wang_higher_index_rapid_decay/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12969` | **Lemma ID:** `LEM-2026-12-06-333316521`
- **Verification:** **CLEAN PASS** — verify_guo_hochs_wang_higher_index_rapid_decay.py PASS 252/252 + GuoHochsWangHigherIndex.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `270381d5efcdce8157542a1ee72e1f328707d46896e81af45253e1b9ab8482f7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact matrix Wassermann heat idempotents P_D^2 = P_D over Q for graded non-square Dirac blocks of indices +2, -1, and +1.
Checked multiplier identity L_p R_1 = I - a_p, exact K-theory trace formula Tr(P_D) - r_- = ind(D), and polynomial Frechet weight submultiplicativity.
Formalized 20 constructive Lean 4.36.0 theorems proving Wassermann matrix idempotence, zero non-kernel trace cancellation, multiplier complementarity, and Frechet weight inequalities.

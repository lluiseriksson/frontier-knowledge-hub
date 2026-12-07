# Sweep #14829 — QK_T(LG(n)) via K-Peterson (`arXiv:2405.17854`, Cycle #1272)

- **Date:** 2026-12-07
- **Paper:** *Quantum K-theory of Lagrangian Grassmannian via parabolic Peterson isomorphism*, `arXiv:2405.17854` (`math.AG`)
- **Contribution:** [#13866 — `contributions/2026-12-07_ikeda_kouno_nakayama_yamaguchi_qk_lg/NOTE.md`](../contributions/2026-12-07_ikeda_kouno_nakayama_yamaguchi_qk_lg/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14859` | **Lemma ID:** `LEM-2026-12-07-333316631`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`577/577` Weyl W(C_n) Coxeter, coset & coweight translation checks, SHA-256 `ccc68894...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `ccc68894`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact W(C_n) Coxeter length ell(v_i) = 2n - i, commutation Lemmas 3.2 & 3.3, and bijection SP(n) <-> W^P satisfying [v(lambda)] = u_{lambda*} across n=2, 3, 4.
Confirmed coweight translation congruence [xi(lambda)] = ell(lambda)*alpha_n^v (Prop 3.4) across 500+ partitions in P^n_C and verified exact LG(2) Chevalley reduction (eq 242).
Formalized 20 zero-axiom Lean 4.36.0 theorems for starPart involution & order reversal, dualPartition length, word-length balance in commutation_2, and J_LG truncation.

# Sweep #8358 — Mixed-Profile Permutation Iterate Threshold (`arXiv:2611.35625`, Cycle #578)

- **Date:** 2026-12-05
- **Paper:** *Mixed-Profile Recovery of Hidden Permutation Iterates*, `arXiv:2611.35625` (`Combinatorics / Permutation Learning Complexity / Sharp Thresholds`)
- **Contribution:** [#8074 — `contributions/2026-12-05_mixed_profile_permutation_iterates/NOTE.md`](../contributions/2026-12-05_mixed_profile_permutation_iterates/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8388` | **Lemma ID:** `LEM-2026-12-05-333315937`
- **Verification:** **CLEAN PASS** — verify_mixed_profile_permutation_iterates.py + MixedProfilePermutationIterates.lean (20 theorems, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `6d10466989071ca0fb82dd911135ea0fc5751e182b10730e7c8458dd3ef6c8ab`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified across all 720 permutations of S_6 that nonterminal batch collisions obey W_k(M) <= min(H_k(D)+b, H_{k-1}(D)) + (k-1)*C_coll deterministically.
Separated the depth-3 zero-collision union-bound breakdown gamma = 4/15 from the actual supply crossover kink gamma = 7/15, plus verified the k=2 thin-boundary counterexample margin (0.81h + 0.45h - h = 0.26h > 0).
Passed 744 pure-stdlib checks (including exact E[Z_a(D)] on S_5 and falling-factorial variance ratios) and 20 zero-axiom Lean 4.36.0 theorems (-DwarningAsError=true, 0 Quot.sound).

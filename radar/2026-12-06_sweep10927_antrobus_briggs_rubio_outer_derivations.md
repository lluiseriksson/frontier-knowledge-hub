# Sweep #10927 — Outer Derivations on Group-Algebra Blocks, Extra-Strong Non-Schur Elements & Linckelmann Conjecture (`arXiv:2601.09602`, Cycle #930)

- **Date:** 2026-12-06
- **Paper:** *Outer derivations on blocks of group algebras*, `arXiv:2601.09602` (`Modular Representation Theory, Hochschild Cohomology & Linckelmann Conjecture`)
- **Contribution:** [#10378 — `contributions/2026-12-06_antrobus_briggs_rubio_outer_derivations/NOTE.md`](../contributions/2026-12-06_antrobus_briggs_rubio_outer_derivations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10957` | **Lemma ID:** `LEM-2026-12-06-333316289`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_antrobus_briggs_rubio_outer_derivations.py`, `-W error`, 7 exact Frattini-p centralizer and extra-strong non-Schur conjugacy-class checks on S_3, S_4, and Frobenius groups, sha256 `6ca463b6be4fde683508c2e0527ae9ffd37e6e113cac8182c8fba3be29c32a3b`) + Lean 4.36.0 (`AntrobusBriggsRubioOuterDerivations.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6ca463b6be4fde683508c2e0527ae9ffd37e6e113cac8182c8fba3be29c32a3b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- BV-Operator Lower Bound (Theorems thm_1_cor, thm_alpha_beta): proves dim HH^1(B) >= |ES(G,P)| via non-vanishing of Tradler's Batalin-Vilkovisky differential.
- Characteristic p > 5 Linckelmann Resolution (Theorems thm_2, thm_3): proves HH^1(B) != 0 for all blocks of S_n, A_n, GL_n(F_q), Lie-type defining characteristic, and maximal-defect blocks at p > 5.

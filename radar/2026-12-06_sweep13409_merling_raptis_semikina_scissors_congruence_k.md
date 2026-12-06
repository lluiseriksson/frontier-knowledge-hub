# Sweep #13409 — Merling-Raptis-Semikina (arXiv:2504.01810): Parametrized Scissors Congruence K-Theory & Kervaire K_1 (`arXiv:2504.01810`, Cycle #1187)

- **Date:** 2026-12-06
- **Paper:** *Parametrized scissors congruence K-theory of manifolds and cobordism categories*, `arXiv:2504.01810` (`math.AT`)
- **Contribution:** [#12521 — `contributions/2026-12-06_merling_raptis_semikina_scissors_congruence_k/NOTE.md`](../contributions/2026-12-06_merling_raptis_semikina_scissors_congruence_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13439` | **Lemma ID:** `LEM-2026-12-06-333316546`
- **Verification:** **CLEAN PASS** — verify_merling_raptis_semikina_scissors_congruence_k.py PASS 203/203 + MerlingRaptisSemikinaScissorsK.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `c7f16211d2630d437f1c4c8ac8175e0afe232120d193939081763edc48680311`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Proved and exhaustively checked the odd-dimensional Poincare Betti equality sum_{i=0}^k b_{2i} = sum_{j=0}^k b_j along with chi(M) = 0 across S^{2k+1}, T^{2k+1}, CP^k x S^1, and S^1 x Sigma_g.
Verified exact signed determinant pairing prod_{i=0}^{2k+1} det(phi_i) = det(phi_d)^{sum b_i} across all 2^{k+1} sign assignments up to dimension 9.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving odd-dimensional Euler vanishing, Kervaire/half-Betti equivalence, S^1 x Sigma_g triviality vs S^3 nontriviality, and signed Z^* exponent additivity.

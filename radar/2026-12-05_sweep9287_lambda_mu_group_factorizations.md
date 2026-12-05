# Sweep #9287 — Computational (lambda, mu)-Fold Factorizations of Finite Abelian Groups (n <= 34) (`arXiv:2611.35385`, Cycle #634)

- **Date:** 2026-12-05
- **Paper:** *A computational approach to (lambda, mu)-fold factorizations of groups (arXiv:2611.35385)*, `arXiv:2611.35385` (`Combinatorics & Group Theory / Group-Ring Factorizations`)
- **Contribution:** [#8953 — `contributions/2026-12-05_lambda_mu_group_factorizations/NOTE.md`](../contributions/2026-12-05_lambda_mu_group_factorizations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9317` | **Lemma ID:** `LEM-2026-12-05-333315993`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_lambda_mu_group_factorizations.py) passed 182 exact group-ring convolution, complement-shift, canonical normalization, and Hillar-Rhea |Aut(G_p)| checks (`CERT_SHA256=27bf3937ac82594e8263cf6d777dc9caccb41df256c58a0e27def7b35b989aac`); Lean 4.36.0 (`LambdaMuGroupFactorizations.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `27bf3937ac82594e8263cf6d777dc9caccb41df256c58a0e27def7b35b989aac`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Checked explicit (lambda, mu)-fold factorizations and complements exhaustively across cyclic orders 15..34 plus noncyclic order-32 2-groups (182 exact checks).
Verified canonical Z_21 normalization x |-> 2x+7 mod 21, Hillar-Rhea automorphism sizes (384 for Z_8xZ_2^2, 128 for Z_8xZ_4, 11232 for Z_3^3), and determinant nonsingularity.
Lean 4 LambdaMuGroupFactorizations.lean verified 20 theorems cleanly (0 bad axioms, CERT_SHA256 27bf3937ac82594e8263cf6d777dc9caccb41df256c58a0e27def7b35b989aac).

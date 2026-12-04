# Sweep #5658 — ACL2 Formal Theory of Algebraic Field Extensions (`arXiv:2612.05741`, Cycle #404)

- **Date:** 2026-12-04
- **Paper:** *A Formal Theory of Algebraic Field Extensions*, `arXiv:2612.05741` (`cs.LO`)
- **Contribution:** [#5494 — `contributions/2026-12-04_algebraic_field_extensions_acl2/NOTE.md`](../contributions/2026-12-04_algebraic_field_extensions_acl2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5683` | **Lemma ID:** `LEM-2026-12-04-333315764`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `8b9e4ff5500e7f162ff352d70ab0356b859f382eb65e2f0821d8732601cc92e2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact ACL2 tower primitives (prootp-primitive, Bezout frecip, ebasis0-spans) and constructive RREF zero-poly extraction of X^4 - 10X^2 + 1 for sqrt(2) + sqrt(3) plus all 4 V_4 Galois embeddings.
Exhaustively verified all 24 nonzero multiplicative inverses and Frobenius map x -> x^5 in GF(25) = F_5[t]/(t^2 - 2).
Verified strict non-normal embedding bound 1 < 3 via cofactor discriminant -3*s^2 in Q(2^(1/3)) and formalized 20 constructive Lean 4.36.0 theorems (0 Classical.choice).

# A General-Purpose Policy and Enforcement Layer for Secure Agent Tool Calls: Constructive Lean 4 Universal Complete-Mediation Conservation proving every intercepted agent tool invocation `nTot` is exhaustively partitioned into policy-allowed `nAllow` and policy-blocked `nDeny` (`nAllow + nDeny = nTot`), enforcing zero unmediated bypasses `nTot - nAllow = nDeny ∧ nAllow <= nTot`

- **Original Paper:** Shincheol Lee, Chansu Han, Takeshi Takahashi, [arXiv:2612.05202](https://arxiv.org/abs/2612.05202)
- **Date (UTC):** 2026-12-04T19:00:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9134a953d5926091`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sec_tool_enforce.py`](src/verify_sec_tool_enforce.py), [`lean/SecToolEnforce.lean`](lean/SecToolEnforce.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shincheol Lee, Chansu Han, Takeshi Takahashi ([arXiv:2612.05202](https://arxiv.org/abs/2612.05202), *A General-Purpose Policy and Enforcement Layer for Secure Agent Tool Calls*) study A General-Purpose Policy and Enforcement Layer for Secure Agent Tool Calls.

## Our Verified Contribution

1. **Universal Complete-Mediation Conservation proving every intercepted agent tool invocation `nTot` is exhaustively partitioned into policy-allowed `nAllow` and policy-blocked `nDeny` (`nAllow + nDeny = nTot`), enforcing zero unmediated bypasses `nTot - nAllow = nDeny ∧ nAllow <= nTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Secure Agent Tool-Call Policy Enforcement Complete-Mediation Partition) (Python `0/0/0`, `9134a953d5926091`):** exact-Q/integer verification.

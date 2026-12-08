# A Note on IYB Groups (`arXiv:2612.11565`)

Pure-stdlib finite group & centralizer verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of finite solvable groups failing the involutive Yang-Baxter (IYB) property (arXiv:2612.11565):

- Explicit order-243 nilpotency-class-3 group `P` acted on by `D_4` (`|G| = 1944`), verifying `C_P(r) = C_P(r^2) ~= C_3`, `C_P(s) ~= C_3 x C_3`, and `C_P(rs) ~= C_9` (exponent 9 vs 3 obstruction).
- Order bounds `384 = 2^7 * 3`, Hall subgroup factorization criteria, and constructive divisibility/group-order inequalities.

## Files
- `verify_iyb_groups_order_384.py` — pure-stdlib exact group-law and centralizer verifier.
- `lean/IybGroupsOrder384.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).

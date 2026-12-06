# Sweep #14345 — Lim & Bayad (arXiv:2611.28769): Exact-Order Mellin Transfer & Prime-Support Filtrations (`arXiv:2611.28769`, Cycle #1233)

- **Date:** 2026-12-06
- **Paper:** *Exact-Order Mellin Transfer and Prime-Support Filtrations*, `arXiv:2611.28769` (`math.NT`)
- **Contribution:** [#13402 — `contributions/2026-12-06_lim_bayad_exact_order_mellin_transfer/NOTE.md`](../contributions/2026-12-06_lim_bayad_exact_order_mellin_transfer/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14375` | **Lemma ID:** `LEM-2026-12-06-333316592`
- **Verification:** **CLEAN PASS** — verify_lim_bayad_exact_order_mellin_transfer.py PASS 158/158 + LimBayadMellinTransfer.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `9bfda55c5de978a7e0e143908e6c8bcfb585120b9b1416f0017a0b9b342c788b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 158/158 exact rational formal power series checks confirming Jordan-Mobius Euler product and derivative jets.
Checked Chebotarev polynomial P_L(z1, z2, z3) on Q(i), Q(sqrt(2)), Q(sqrt(-2)) <= Q(zeta_8) with P_L(0,0,0)=0 and pairwise intersection degree 1.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including mellin_order_strict_drop, taylor_shift_neg2_sign_even, and compositum_degree_product.

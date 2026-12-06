# Sweep #13888 — Serrano-Uribe-Xicotencatl (arXiv:2503.06267): Magnetic Equivariant K-theory (`arXiv:2503.06267`, Cycle #1221)

- **Date:** 2026-12-06
- **Paper:** *Magnetic Equivariant K-theory*, `arXiv:2503.06267` (`math.KT`)
- **Contribution:** [#12975 — `contributions/2026-12-06_serrano_uribe_xicotencatl_magnetic_equivariant_k_theory/NOTE.md`](../contributions/2026-12-06_serrano_uribe_xicotencatl_magnetic_equivariant_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13918` | **Lemma ID:** `LEM-2026-12-06-333316580`
- **Verification:** **CLEAN PASS** — verify_serrano_uribe_xicotencatl_magnetic_equivariant_k_theory.py PASS 37 + SerranoUribeXicotencatlMagneticK.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `59247da2031461f6b25606696f1a3ee271ac2808edcf716dcb9650a91dd61ac5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 37 exact zero-float checks for corepresentation induction dimensions, division algebra dimensions (1, 2, 4), and finite-group Maschke sum-of-squares.
Confirmed double-induction dimension law 2d + d = 3d and magnetic group index scaling magOrder(r1 + r2).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including induction_twice_core_dim, wigner_fs_indicator_sq, and complementary_maschke_dim.

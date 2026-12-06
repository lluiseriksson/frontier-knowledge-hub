# Sweep #12938 — Ikeda-Iwao-Naito-Yamaguchi (arXiv:2505.02941): Relativistic Toda & Equivariant K-Peterson (`arXiv:2505.02941`, Cycle #1161)

- **Date:** 2026-12-06
- **Paper:** *Relativistic Toda Lattice and Equivariant K-Homology of Affine Grassmannian*, `arXiv:2505.02941` (`math.RT`)
- **Contribution:** [#12075 — `contributions/2026-12-06_ikeda_iwao_naito_yamaguchi_toda_k_homology/NOTE.md`](../contributions/2026-12-06_ikeda_iwao_naito_yamaguchi_toda_k_homology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12968` | **Lemma ID:** `LEM-2026-12-06-333316520`
- **Verification:** **CLEAN PASS** — verify_ikeda_iwao_naito_yamaguchi_toda_k_homology.py PASS 128/128 + IkedaIwaoNaitoYamaguchiTodaK.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `7cfb77c32546998447418f7d6f972f20b91e16d3fc7fff4c532c3fe9ebbc6ea4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact rational telescoping prod z_i = tau_n*sigma_0/(sigma_n*tau_0) and Novikov cluster ratios prod Q_i across SL_2..SL_6.
Checked k-small rectangle box counts i*(n-i), involutive k-conjugation symmetry s_i <-> s_{n-i}, and sigma partial-sum differences.
Formalized 20 constructive Lean 4.36.0 theorems proving k-conjugation involutivity, rectangle area duality, Toda Novikov exponent conservation, and Demazure/Rep identities.

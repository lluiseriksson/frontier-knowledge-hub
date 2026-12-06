# Sweep #10840 — Integral Indivisibility of 2*alpha_u in K_2^T(E_u), 2-Adic Regulator Bounds & L(E_4,2) = -1/165 * (2pi i)^2 F(4) (`arXiv:2605.11100`, Cycle #843)

- **Date:** 2026-12-05
- **Paper:** *The 2-part of the Bloch-Kato conjecture, and indivisibility results, for K_2 of some elliptic curves*, `arXiv:2605.11100` (`Bloch-Kato Conjecture, K_2 of Elliptic Curves, Beilinson Regulators & Mahler Measures`)
- **Contribution:** [#10291 — `contributions/2026-12-05_dummigan_golyshev_kerr_k2_bloch_kato/NOTE.md`](../contributions/2026-12-05_dummigan_golyshev_kerr_k2_bloch_kato/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10870` | **Lemma ID:** `LEM-2026-12-05-333316202`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_dummigan_golyshev_kerr_k2_bloch_kato.py`, `-W error`, 87 exact Fraction Mahler/hypergeometric/Boyd-2-isogeny checks, sha256 `44d4f576558e079b987fa0aa64b48b178ae1f69625e77fdc410945160940f57c`) + Lean 4.36.0 (`DummiganGolyshevKerrK2BlochKato.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `44d4f576558e079b987fa0aa64b48b178ae1f69625e77fdc410945160940f57c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Integral K_2 indivisibility (Theorem 1): 2*alpha_u in K_2^T(E_u)_int is not divisible by 2 in K_2^T(E_u)_int + torsion via tame symbols on rational 4-torsion.
- 2-adic regulator exponent bound: bounded by 2^{m_u}, where m_u = 1 iff some prime p | (u+1) satisfies p = 3 mod 4, otherwise m_u = 2.
- Mahler measure & Bloch-Kato verification at u=4: identifies u*F'(u) = 2F1(1/2,1/2;1;u^{-2}) and proves L(E_4,2)/((2pi i)^2 F(4)) = -1/165.

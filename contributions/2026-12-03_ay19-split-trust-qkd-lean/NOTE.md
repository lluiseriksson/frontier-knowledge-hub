# Epsilon-Framework Analysis of Split-Trust AY19 QKD: Constructive Lean 4 TWO Zero-Axiom [] Proofs (Universal XOR Split-Trust Recovery & Exhaustive 16-State BB84 Intercept-Resend QBER = 1/4) + Universal Epsilon-Composability Bound

- **Original Paper:** Ryan Parker, Daniel Shiu, Sophie Stevens, [arXiv:2612.04107](https://arxiv.org/abs/2612.04107)
- **Date (UTC):** 2026-12-03T11:43:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c0fac4be605f9051`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ay19_split_trust_qkd.py`](src/verify_ay19_split_trust_qkd.py), [`lean/AY19SplitTrustQKD.lean`](lean/AY19SplitTrustQKD.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ryan Parker, Daniel Shiu, and Sophie Stevens ([arXiv:2612.04107](https://arxiv.org/abs/2612.04107), *An epsilon-framework analysis of the split-trust AY19 protocol*) analyze composable security of the split-trust BB84-extension QKD protocol AY19 within the epsilon-framework.

## Our Verified Contribution

1. **TWO Zero-Axiom `[]` Proofs: Universal `Bool` XOR Split-Trust Secret-Sharing Recovery `xor kA (xor s kA) = s` & Exhaustive 16-Configuration BB84/AY19 Basis-Sifting (`8/16 = 1/2`) and Intercept-Resend QBER (`1/4`) Kernel + Universal Composable Epsilon-Framework Triangle Bound `d_03 <= e_corr + e_sec + e_pe` (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively split-trust correctness, intercept-resend error rate, and composable error accumulation.
2. **Exact-`Q` Split-Trust Marginal Secrecy `(1/2, 1/2)`, 16-State BB84 QBER `1/4` & Epsilon-Budget Audit (Python `0/0/0`):** certifies exact QKD protocol invariants.

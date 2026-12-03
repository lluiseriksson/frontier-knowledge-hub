# Characters of E_6, E_7, E_8 at Involutions: Weyl Skew-Vanishing, Zero-Axiom Tables 1–6 Kernel Cert & First-Principles 240-Root / Spin(10) Weyl Dim Audit

- **Original Paper:** Chayan Karmakar, [arXiv:2612.01171](https://arxiv.org/abs/2612.01171)
- **Date (UTC):** 2026-12-03T00:04:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`43409517944aaf48`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_exceptional_involution_chars.py`](src/verify_exceptional_involution_chars.py), [`lean/ExceptionalInvolutionChars.lean`](lean/ExceptionalInvolutionChars.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chayan Karmakar ([arXiv:2612.01171](https://arxiv.org/abs/2612.01171), *Characters of `E_6(C)`, `E_7(C)` and `E_8(C)` at involutions*) proves skew-invariance (`lem:skew`), `E_7` central vanishing (`lem:E7central`), and polynomial reduction (`thm:reduction`), tabulating all inner involution classes, `P/2P` Weyl orbits, coset splits `R_1 + R_2`, and the 12-term `Spin(10)` alternating dimension sum giving `chi_{varpi_1}(t_{D_5}) = 2^{-15} * (-163840) = -5`.

## Our Verified Contribution

1. **Weyl Skew-Vanishing, Signed-Pair Cancellation & Zero-Axiom Tables 1–6 Cert (Lean 4):** Proves abstract reflection skew-vanishing (`N(s x) = -N x, s x = x => N x = 0`), signed-pair cancellation (`lem:E7central` core), the closed-form adjoint character `chi_adj(t) = rk + 4|Phi_t^+| - 2|Phi^+|`, and a **zero-axiom (`[]`) kernel certificate** verifying ALL 7 adjoint characters, `P/2P` partitions (`2^6, 2^7, 2^8`), Weyl coset factorizations & `R_1 + R_2` splits, and the 12-term `Spin(10)` sum `-163840 = -5 * 2^{15}`.
2. **First-Principles `E_8/E_7/E_6` Root-System & `Spin(10)` Weyl Dimension Audit (Python `0/0/0`):** Constructs all `240` `E_8`, `126` `E_7`, and `72` `E_6` roots in exact integer coordinates, computes all 7 centralizer counts `|Phi_t^+|` (`20, 16; 31, 28, 36; 64, 56`) from fundamental coweights, and evaluates the exact `D_5` Weyl dimension formula on all `12` weights of Table 6 (`12/12` match, sum `-163840`).

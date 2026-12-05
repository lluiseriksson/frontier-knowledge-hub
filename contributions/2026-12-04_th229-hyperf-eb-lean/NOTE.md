# Crucial Role of Hyperfine Resolution in Electronic Bridge Excitation of the $^{229}$Th Nucleus: Constructive Lean 4 Universal Hyperfine Multiplet Span proving doubled nuclear spin `i2` and electronic angular momentum `j2` span `Int.natAbs ((i2 : Int) - (j2 : Int)) <= i2 + j2` with exact triangle-rule width `(i2 + j2) - Int.natAbs ((i2 : Int) - (j2 : Int)) = 2 * min i2 j2`.

- **Original Paper:** Yan Zhang, Dongni Chen, Wu Wang, Shan-Gui Zhou, [arXiv:2612.05545](https://arxiv.org/abs/2612.05545)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d333b7efa7e32616`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_th229_hyperf_eb.py`](src/verify_th229_hyperf_eb.py), [`lean/Th229HyperfEb.lean`](lean/Th229HyperfEb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yan Zhang, Dongni Chen, Wu Wang, Shan-Gui Zhou ([arXiv:2612.05545](https://arxiv.org/abs/2612.05545), *Crucial Role of Hyperfine Resolution in Electronic Bridge Excitation of the $^{229}$Th Nucleus*) study Crucial Role of Hyperfine Resolution in Electronic Bridge Excitation of the $^{229}$Th Nucleus.

## Our Verified Contribution

1. **Universal Hyperfine Multiplet Span proving doubled nuclear spin `i2` and electronic angular momentum `j2` span `Int.natAbs ((i2 : Int) - (j2 : Int)) <= i2 + j2` with exact triangle-rule width `(i2 + j2) - Int.natAbs ((i2 : Int) - (j2 : Int)) = 2 * min i2 j2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Th-229 Hyperfine Angular-Momentum Coupling Span Identity) (Python `0/0/0`, `d333b7efa7e32616`):** exact-Q/integer verification.

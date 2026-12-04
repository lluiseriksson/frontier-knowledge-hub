# New Product Forecasting in CPG & Retail: Constructive Lean 4 Universal retail stock conservation proving whenever fulfilled demand `d` does not exceed available stock `s0 + r` (`d <= s0 + r`), ending inventory plus sales equals total supplied stock (`(s0 + r - d) + d = s0 + r`)

- **Original Paper:** Ankur Verma, Ankit Raj, [arXiv:2612.00936](https://arxiv.org/abs/2612.00936)
- **Date (UTC):** 2026-12-04T12:05:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`658c62e9a564cad8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cpg_newprod_inv.py`](src/verify_cpg_newprod_inv.py), [`lean/CpgNewprodInv.lean`](lean/CpgNewprodInv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ankur Verma, Ankit Raj ([arXiv:2612.00936](https://arxiv.org/abs/2612.00936), *New Product Forecasting in CPG & Retail*) study New Product Forecasting in CPG & Retail.

## Our Verified Contribution

1. **Universal retail stock conservation proving whenever fulfilled demand `d` does not exceed available stock `s0 + r` (`d <= s0 + r`), ending inventory plus sales equals total supplied stock (`(s0 + r - d) + d = s0 + r`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CPG Retail New-Product Launch Inventory Conservation Law) (Python `0/0/0`, `658c62e9a564cad8`):** exact-Q/integer verification.

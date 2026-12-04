# VeriScope: Measuring Verification-Ready Verilog Artifacts: Constructive Lean 4 Universal RTL-readiness funnel proving whenever verification-ready Verilog artifacts `v` satisfy `v <= c <= g` against compiling `c` and total generated `g`, compile drops plus verification drops equal exact total drops (`(g - c) + (c - v) = g - v`)

- **Original Paper:** Wei Zhang, Jian Yang, Jiajun Wu, Junhang Cheng, Chufan He, Yihang Lou, [arXiv:2612.01356](https://arxiv.org/abs/2612.01356)
- **Date (UTC):** 2026-12-04T09:45:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bd71841be572b880`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_veriscope_rtl_ready.py`](src/verify_veriscope_rtl_ready.py), [`lean/VeriscopeRtlReady.lean`](lean/VeriscopeRtlReady.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wei Zhang, Jian Yang, Jiajun Wu, Junhang Cheng, Chufan He, Yihang Lou ([arXiv:2612.01356](https://arxiv.org/abs/2612.01356), *VeriScope: Measuring Verification-Ready Verilog Artifacts*) study VeriScope: Measuring Verification-Ready Verilog Artifacts.

## Our Verified Contribution

1. **Universal RTL-readiness funnel proving whenever verification-ready Verilog artifacts `v` satisfy `v <= c <= g` against compiling `c` and total generated `g`, compile drops plus verification drops equal exact total drops (`(g - c) + (c - v) = g - v`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VeriScope Verilog Verification-Readiness Funnel Conservation) (Python `0/0/0`, `bd71841be572b880`):** exact-Q/integer verification.

# InFormal: An Open-Source Formal Verifier for SystemVerilog: Constructive Lean 4 Universal SVA-Property Outcome Conservation proving SystemVerilog assertions `nTot` partitioned into formally proved `nPrv`, counterexample-refuted `nCex`, and bounded-only `nBnd` (`nPrv + nCex + nBnd = nTot`) satisfy `nPrv + nCex <= nTot ∧ nTot - (nPrv + nCex) = nBnd`

- **Original Paper:** Mayur Kubavat, [arXiv:2612.05161](https://arxiv.org/abs/2612.05161)
- **Date (UTC):** 2026-12-04T19:00:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a79e82dedf75b463`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_informal_sv_ver.py`](src/verify_informal_sv_ver.py), [`lean/InformalSvVer.lean`](lean/InformalSvVer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mayur Kubavat ([arXiv:2612.05161](https://arxiv.org/abs/2612.05161), *InFormal: An Open-Source Formal Verifier for SystemVerilog*) study InFormal: An Open-Source Formal Verifier for SystemVerilog.

## Our Verified Contribution

1. **Universal SVA-Property Outcome Conservation proving SystemVerilog assertions `nTot` partitioned into formally proved `nPrv`, counterexample-refuted `nCex`, and bounded-only `nBnd` (`nPrv + nCex + nBnd = nTot`) satisfy `nPrv + nCex <= nTot ∧ nTot - (nPrv + nCex) = nBnd` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (InFormal Open-Source SystemVerilog Assertion-Verification Partition Conservation) (Python `0/0/0`, `a79e82dedf75b463`):** exact-Q/integer verification.

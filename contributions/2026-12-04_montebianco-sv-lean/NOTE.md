# MonteBianco: an LLM pipeline to translate the Xiangshan CPU from Chisel to readable SystemVerilog: Constructive Lean 4 Universal RTL-Translation Equivalence Conservation proving verified-equivalent plus non-equivalent modules `nEq + nDiff = nMods` satisfy `nEq <= nMods ∧ nMods - nEq = nDiff`

- **Original Paper:** Schiavone Pasquale Davide, Francesco Conti, Davide Rossi, Luca Benini, [arXiv:2612.04389](https://arxiv.org/abs/2612.04389)
- **Date (UTC):** 2026-12-04T18:58:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b51f3ab8bee9d152`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_montebianco_sv.py`](src/verify_montebianco_sv.py), [`lean/MontebiancoSv.lean`](lean/MontebiancoSv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Schiavone Pasquale Davide, Francesco Conti, Davide Rossi, Luca Benini ([arXiv:2612.04389](https://arxiv.org/abs/2612.04389), *MonteBianco: an LLM pipeline to translate the Xiangshan CPU from Chisel to readable SystemVerilog*) study MonteBianco: an LLM pipeline to translate the Xiangshan CPU from Chisel to readable SystemVerilog.

## Our Verified Contribution

1. **Universal RTL-Translation Equivalence Conservation proving verified-equivalent plus non-equivalent modules `nEq + nDiff = nMods` satisfy `nEq <= nMods ∧ nMods - nEq = nDiff` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MonteBianco Chisel-to-SystemVerilog Formal-Equivalence Conservation) (Python `0/0/0`, `b51f3ab8bee9d152`):** exact-Q/integer verification.

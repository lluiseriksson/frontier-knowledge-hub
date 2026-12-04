# When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools: Constructive Lean 4 Universal Knowledge-Action Gap Conservation proving that among `nFlag` correctly flagged corrupted tool outputs split into safely halted `nHalt` and erroneously acted-upon `nAct` (`nHalt + nAct = nFlag`), positive gap `1 <= nAct` implies `nHalt < nFlag ∧ nFlag - nHalt = nAct`

- **Original Paper:** Yuze Gao, Yu Yuan, [arXiv:2612.04866](https://arxiv.org/abs/2612.04866)
- **Date (UTC):** 2026-12-04T18:59:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`39f06f3e6a0e1d20`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_corrupt_tool_gap.py`](src/verify_corrupt_tool_gap.py), [`lean/CorruptToolGap.lean`](lean/CorruptToolGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuze Gao, Yu Yuan ([arXiv:2612.04866](https://arxiv.org/abs/2612.04866), *When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools*) study When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools.

## Our Verified Contribution

1. **Universal Knowledge-Action Gap Conservation proving that among `nFlag` correctly flagged corrupted tool outputs split into safely halted `nHalt` and erroneously acted-upon `nAct` (`nHalt + nAct = nFlag`), positive gap `1 <= nAct` implies `nHalt < nFlag ∧ nFlag - nHalt = nAct` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tool-Using Agent Flagged-Corruption Knowledge-Action Gap Accounting) (Python `0/0/0`, `39f06f3e6a0e1d20`):** exact-Q/integer verification.

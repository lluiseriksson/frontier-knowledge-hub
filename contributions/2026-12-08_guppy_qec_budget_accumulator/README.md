# Cycle #2060 — Guppy FT Steane QEC Insertion Cost Accumulator & HHL Mirrored Gate Budget (`arXiv:2612.11582`)

- **Paper:** Pablo Andres-Martinez, Henry Semenenko, Maximilian Rüsch, Callum Macpherson, Alec Edgington, Douglas Wilson, Seyon Sivarajah, *Fault-Tolerant Compilation of Guppy Programs*, [`arXiv:2612.11582`](https://arxiv.org/abs/2612.11582) (`quant-ph`).
- **Verification scripts:**
  - Zero-float exact integer/rational verifier: [`verify_guppy_qec_budget_accumulator.py`](./verify_guppy_qec_budget_accumulator.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/GuppyQecBudgetAccumulator.lean`](./lean/GuppyQecBudgetAccumulator.lean)

## Verified Core Results
1. **QEC Cycle Insertion Policy (`sec:features`):** Exact verification of per-block accumulated fault cost tracking `acc_k <= Theta` (`Theta = 15`), reset invariants upon syndrome extraction, and quotient/remainder QEC trigger counts over logical gate sequences.
2. **Mirrored HHL Benchmark Resource Accounting (`sec:case_study`):** Exact integer/rational accounting for the 5-qubit HHL core (`14` $T$-gates, `15` two-qubit gates; mirrored `28` $T$-gates + `30` CX = `58` total fault-cost units -> `3` full threshold-15 QEC triggers and residual cost `13 < 15`).

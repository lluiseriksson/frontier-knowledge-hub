# Sweep #5878 — Undecidability of stationarity for signed ReLU Hawkes processes: Constructive Lean 4 Universal Signed-Kernel Imbalance Identity proving positive excitation and inhibition weights `(ePos, eNeg)` satisfy `min ePos eNeg + Int.natAbs ((ePos : Int) - (eNeg : Int)) = max ePos eNeg`, vanishing iff balanced (`ePos = eNeg`) (`arXiv:2612.04766`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Boris Baeumer, Conor Kresin ([arXiv:2612.04766](https://arxiv.org/abs/2612.04766))
- **Contribution:** `contributions/2026-12-04_relu-hawkes-und-lean` (#5702)
- **Verification:** Python `0/0/0` (`7764935614e03770`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Signed-Kernel Imbalance Identity proving positive excitation and inhibition weights `(ePos, eNeg)` satisfy `min ePos eNeg + Int.natAbs ((ePos : Int) - (eNeg : Int)) = max ePos eNeg`, vanishing iff balanced (`ePos = eNeg`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Signed ReLU-Hawkes Excitation-Inhibition Balance Law) (`0/0/0`):** exact arithmetic audit (`7764935614e03770`).

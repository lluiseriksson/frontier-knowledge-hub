# Undecidability of stationarity for signed ReLU Hawkes processes: Constructive Lean 4 Universal Signed-Kernel Imbalance Identity proving positive excitation and inhibition weights `(ePos, eNeg)` satisfy `min ePos eNeg + Int.natAbs ((ePos : Int) - (eNeg : Int)) = max ePos eNeg`, vanishing iff balanced (`ePos = eNeg`)

- **Original Paper:** Boris Baeumer, Conor Kresin, [arXiv:2612.04766](https://arxiv.org/abs/2612.04766)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7764935614e03770`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_relu_hawkes_und.py`](src/verify_relu_hawkes_und.py), [`lean/ReluHawkesUnd.lean`](lean/ReluHawkesUnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Boris Baeumer, Conor Kresin ([arXiv:2612.04766](https://arxiv.org/abs/2612.04766), *Undecidability of stationarity for signed ReLU Hawkes processes*) study Undecidability of stationarity for signed ReLU Hawkes processes.

## Our Verified Contribution

1. **Universal Signed-Kernel Imbalance Identity proving positive excitation and inhibition weights `(ePos, eNeg)` satisfy `min ePos eNeg + Int.natAbs ((ePos : Int) - (eNeg : Int)) = max ePos eNeg`, vanishing iff balanced (`ePos = eNeg`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Signed ReLU-Hawkes Excitation-Inhibition Balance Law) (Python `0/0/0`, `7764935614e03770`):** exact-Q/integer verification.

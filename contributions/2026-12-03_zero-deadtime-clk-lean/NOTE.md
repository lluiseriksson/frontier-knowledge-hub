# A zero-dead-time optical lattice clock with continuously renewed atoms: Constructive Lean 4 Universal optical-clock duty-cycle optimality theorem (`Tint > 0`, `Tdead : Nat`)

- **Original Paper:** Ryoto Takeuchi, Koki Nishida, Shigenori Tsuji, Shoichi Okaba, Ichiro Ushijima, Masao Takamoto, [arXiv:2612.00620](https://arxiv.org/abs/2612.00620)
- **Date (UTC):** 2026-12-03T22:41:34Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf28fb973d4413bb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_zero_deadtime_clk.py`](src/verify_zero_deadtime_clk.py), [`lean/ZeroDeadtimeClk.lean`](lean/ZeroDeadtimeClk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ryoto Takeuchi, Koki Nishida, Shigenori Tsuji, Shoichi Okaba, Ichiro Ushijima, Masao Takamoto ([arXiv:2612.00620](https://arxiv.org/abs/2612.00620), *A zero-dead-time optical lattice clock with continuously renewed atoms*) study A zero-dead-time optical lattice clock with continuously renewed atoms.

## Our Verified Contribution

1. **Universal optical-clock duty-cycle optimality theorem (`Tint > 0`, `Tdead : Nat`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Zero-Dead-Time Optical Lattice Clock: Exact Unity Interrogation Duty-Cycle Law) (Python `0/0/0`, `cf28fb973d4413bb`):** exact-Q/integer verification.

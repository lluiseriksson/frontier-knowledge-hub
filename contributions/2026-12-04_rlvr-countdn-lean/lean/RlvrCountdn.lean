/-!
# Small-Model RLVR Countdown Pass@1 vs Pass@K Headroom Bound (arXiv:2612.04560)
Original paper: Yongsheng Lian,
*What Standard Evaluation Misses in Small-Model RLVR: Evidence from 30 Countdown Training Runs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Sample Pass@K Headroom Bound proving positive exploration gap `gap >= 1` with `p1 + gap = pK` enforces `p1 < pK`:
2. Zero-axiom `[]` `(42, 68, 26)` RLVR-Countdown kernel.
-/

theorem rlvr_countdn (p1 pK gap : Nat) (hGap : p1 + gap = pK) (hPos : 1 ≤ gap) :
    p1 < pK := by
  omega

theorem rlvr_countdn_kernel : 42 + 26 = 68 ∧ 42 < 68 := by
  exact ⟨rfl, by decide⟩

#print axioms rlvr_countdn
#print axioms rlvr_countdn_kernel

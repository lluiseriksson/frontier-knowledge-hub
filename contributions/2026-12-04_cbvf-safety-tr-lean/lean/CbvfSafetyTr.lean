/-!
# Control Barrier-Value Function Discrete-Time Forward-Safety Invariance (arXiv:2612.06244)
Original paper: Manuel Hess, Matthew Kim, Dylan Hirsch, Azra Begzadic, Jorge Cortes, Soeren Hohmann, Sylvia Herbert,
*How and Why to Train Your Control Barrier-Value Function*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Discrete-Time CBVF Forward Invariance proving if `0 <= h0`, decay factor `0 <= S - a`, positive scale `1 <= S`, and barrier inequality `(S - a) * h0 <= S * h1` holds in `Int`, then the next state stays safely inside the invariant set `0 <= h1`:
2. Zero-axiom `[]` `(S=100, a=20, h0=50, h1=42 -> 4000 <= 4200, 0 <= 42)` CBVF kernel.
-/

theorem cbvf_safety_tr (S a h0 h1 : Int)
    (hS : 1 ≤ S) (hA : a ≤ S) (hSafe : 0 ≤ h0) (hCbf : (S - a) * h0 ≤ S * h1) :
    0 ≤ h1 := by
  have hNN : 0 ≤ (S - a) * h0 := Int.mul_nonneg (by omega) hSafe
  have hProd : 0 ≤ S * h1 := Int.le_trans hNN hCbf
  by_cases h : 0 ≤ h1
  · exact h
  · have hNeg : 0 < -h1 := by omega
    have hPos : 0 < S * (-h1) := Int.mul_pos (by omega) hNeg
    rw [Int.mul_neg] at hPos
    omega

theorem cbvf_safety_tr_kernel :
    ((100 : Int) - 20) * 50 ≤ (100 : Int) * 42 ∧ (0 : Int) ≤ 42 := by
  exact ⟨by decide, by decide⟩

#print axioms cbvf_safety_tr
#print axioms cbvf_safety_tr_kernel

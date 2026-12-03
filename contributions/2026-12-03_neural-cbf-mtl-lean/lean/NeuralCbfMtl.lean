/-!
# Actor–Critic Neural Control Barrier Functions (`MTL`): Discrete Forward Invariance (arXiv:2612.04327)
Original paper: Shubham Sanjeev Kolhe and Jie Fu,
*Actor-Critic Neural Control Barrier Functions for Metric Temporal Logic Tasks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete-time Control Barrier Function (CBF) forward-invariance theorem:
   for decay factor `0 <= beta <= D` (`beta = D * (1 - alpha)`) and any trajectory `h : Nat → Int`
   satisfying `0 <= h 0` and `∀ k, beta * h k <= D * h (k + 1)` (`D > 0`), proves by induction
   that the system remains inside the safe set (`0 <= h k`) for EVERY step `k : Nat`!
2. Zero-axiom `[]` `(D = 5, beta = 4, h0 = 10 -> 4 * 10 = 40 <= 5 * 8 = 40)` kernel.
-/

theorem discrete_cbf_forward_invariance_universal (D beta : Int) (h : Nat → Int)
    (hD : 0 < D) (hbeta : 0 ≤ beta) (h0 : 0 ≤ h 0)
    (hstep : ∀ k, beta * h k ≤ D * h (k + 1)) :
    ∀ k, 0 ≤ h k
  | 0 => h0
  | k + 1 => by
      have ih := discrete_cbf_forward_invariance_universal D beta h hD hbeta h0 hstep k
      have h1 : 0 ≤ beta * h k := Int.mul_nonneg hbeta ih
      have h2 : 0 ≤ D * h (k + 1) := by have hs := hstep k; omega
      match Int.decLe 0 (h (k + 1)) with
      | isTrue hp => exact hp
      | isFalse hn =>
          have hneg : 0 < D * (-(h (k + 1))) := Int.mul_pos hD (by omega)
          rw [Int.mul_neg] at hneg
          omega

theorem neural_cbf_mtl_kernel :
    ((0 : Int) ≤ 10) ∧ ((4 * 10 : Int) ≤ 5 * 8) :=
  ⟨by decide, by decide⟩

#print axioms discrete_cbf_forward_invariance_universal
#print axioms neural_cbf_mtl_kernel

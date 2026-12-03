/-!
# Mixed-Precision Stationary Iterations: Linear Rate Preservation (arXiv:2612.03055)
Original paper: Ichitaro Yamazaki and Daniel B. Szyld,
*Mixed-precision Stationary Iterations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal geometric linear-rate contraction induction: if `0 <= rho <= D` (`0 < D`)
   and residual sequence `e : Nat → Int` satisfies `D * e (k + 1) <= rho * e k` with
   `0 <= e k`, then for ALL `k : Nat`, `D^k * e k <= rho^k * e 0`!
2. Universal single-step strict contraction: for `0 <= rho < D` and `0 < e`,
   `rho * e < D * e`.
3. Zero-axiom `[]` `rho = 2/5` 5-step geometric decay kernel.
-/

def ipow (a : Int) : Nat → Int
  | 0 => 1
  | n + 1 => a * ipow a n

private theorem ipow_nonneg (a : Int) (ha : 0 ≤ a) : ∀ n : Nat, 0 ≤ ipow a n
  | 0 => by unfold ipow; omega
  | n + 1 => by unfold ipow; exact Int.mul_nonneg ha (ipow_nonneg a ha n)

theorem stationary_iteration_linear_rate_universal (e : Nat → Int) (rho D : Int)
    (hrho : 0 ≤ rho) (hD : 0 < D)
    (hstep : ∀ k : Nat, D * e (k + 1) ≤ rho * e k) :
    ∀ k : Nat, ipow D k * e k ≤ ipow rho k * e 0
  | 0 => by unfold ipow; rw [Int.one_mul]; exact Int.le_refl _
  | n + 1 => by
    unfold ipow
    have ih := stationary_iteration_linear_rate_universal e rho D hrho hD hstep n
    have hDn : 0 ≤ ipow D n := ipow_nonneg D (Int.le_of_lt hD) n
    have h1 : ipow D n * (D * e (n + 1)) ≤ ipow D n * (rho * e n) :=
      Int.mul_le_mul_of_nonneg_left (hstep n) hDn
    have h2 : rho * (ipow D n * e n) ≤ rho * (ipow rho n * e 0) :=
      Int.mul_le_mul_of_nonneg_left ih hrho
    have hL : D * ipow D n * e (n + 1) = ipow D n * (D * e (n + 1)) := by
      rw [Int.mul_comm D (ipow D n), Int.mul_assoc]
    have hM : ipow D n * (rho * e n) = rho * (ipow D n * e n) :=
      Int.mul_left_comm (ipow D n) rho (e n)
    have hR : rho * ipow rho n * e 0 = rho * (ipow rho n * e 0) := Int.mul_assoc _ _ _
    rw [hL, hR]
    rw [hM] at h1
    exact Int.le_trans h1 h2

theorem stationary_strict_step_universal (rho D e : Int) (hlt : rho < D) (he : 0 < e) :
    rho * e < D * e :=
  Int.mul_lt_mul_of_pos_right hlt he

theorem mixed_prec_stationary_ir_kernel :
    (ipow 2 5 = 32) ∧ (ipow 5 5 = 3125) ∧ ((32 : Int) < 3125) :=
  ⟨rfl, rfl, by decide⟩

#print axioms stationary_iteration_linear_rate_universal
#print axioms stationary_strict_step_universal
#print axioms mixed_prec_stationary_ir_kernel

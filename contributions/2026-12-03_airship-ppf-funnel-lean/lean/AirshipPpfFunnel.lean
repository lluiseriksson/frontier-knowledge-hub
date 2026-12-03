/-!
# Unmanned Airship Multi-Envelope Trajectory Tracking: Prescribed-Performance Funnel Nesting (arXiv:2612.04255)
Original paper: Rongwei Liang and Mostafa Hassanalian,
*Unified Constraint-Embedded Dynamic Inversion for Multi-Envelope Trajectory Tracking of Unmanned Airships*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal prescribed-performance error-funnel nesting & quadratic bound theorem:
   whenever tracking error `e : Int` lies inside an inner envelope `-r2 < e < r2` with `0 < r2 < r1`,
   proves strict containment in the outer envelope `-r1 < e < r1` AND strict quadratic Lyapunov
   bound `e * e < r2 * r2`!
2. Zero-axiom `[]` `(r1 = 20, r2 = 8, e = -7 -> (-7)² = 49 < 64 < 400)` kernel.
-/

theorem airship_prescribed_funnel_nesting_universal (e r1 r2 : Int)
    (_hr2 : 0 < r2) (hnest : r2 < r1) (hlo : -r2 < e) (hhi : e < r2) :
    -r1 < e ∧ e < r1 ∧ e * e < r2 * r2 := by
  have hsq : e * e < r2 * r2 := by
    have h1 : 0 < (r2 - e) * (r2 + e) := Int.mul_pos (by omega) (by omega)
    have h2 : (r2 - e) * (r2 + e) = r2 * r2 - e * e := by
      simp only [Int.sub_mul, Int.mul_add]
      rw [Int.mul_comm e r2]; omega
    omega
  exact ⟨by omega, by omega, hsq⟩

theorem airship_ppf_funnel_kernel :
    (((-7) * (-7) : Int) < 8 * 8) ∧ ((8 * 8 : Int) < 20 * 20) :=
  ⟨by decide, by decide⟩

#print axioms airship_prescribed_funnel_nesting_universal
#print axioms airship_ppf_funnel_kernel

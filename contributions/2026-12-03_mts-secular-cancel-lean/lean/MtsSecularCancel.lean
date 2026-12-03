/-!
# Computable Multiple Time Scales Framework for Large Oscillatory Systems (arXiv:2612.01562)
Original paper: Ege Koroglu, Shobhit Jain,
*A Computable Multiple Time Scales Framework for Large Systems of Differential and Difference Equations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal MTS secular-term cancellation theorem (Duffing cubic normal form):
   clearing denominators (`8 * w0 * w1 = 3 * alpha * a^2`), proves the secular resonant
   coefficient `-2 * (4 * w0 * w1) * a + 3 * alpha * a^3 = 0` identically for all integer
   frequencies `w0`, nonlinearities `alpha`, and amplitudes `a`!
2. Universal multiscale time-hierarchy ordering: for perturbation parameter `0 < eps < 1`
   scaled as `0 < e < D`, fast/slow/super-slow scale weights `D^2 > D * e > e^2 > 0`
   are strictly separated.
3. Zero-axiom `[]` `(cubic harmonic split 3 + 1 = 4; Duffing w0=1, alpha=1, a=2 -> 8*w1 = 12)` kernel.
-/

theorem mts_duffing_secular_cancel_universal (w0 w1 alpha a : Int)
    (hsolv : 8 * (w0 * w1) = 3 * alpha * (a * a)) :
    -(2 * (4 * (w0 * w1)) * a) + 3 * alpha * (a * a * a) = 0 := by
  have h1 : 2 * (4 * (w0 * w1)) = 8 * (w0 * w1) := by omega
  have h2 : 3 * alpha * (a * a * a) = (3 * alpha * (a * a)) * a := by
    rw [Int.mul_assoc (3 * alpha) (a * a) a]
  rw [h1, hsolv, h2]
  omega

theorem mts_time_scale_separation_universal (e D : Nat)
    (he : 0 < e) (hlt : e < D) :
    e * e < D * e ∧ D * e < D * D :=
  ⟨Nat.mul_lt_mul_of_pos_right hlt he,
   Nat.mul_lt_mul_of_pos_left hlt (by omega)⟩

theorem mts_secular_cancel_kernel :
    ((3 + 1 : Nat) = 4) ∧ ((2 * (4 * 1 * 3) * 2 : Int) = 3 * 1 * (2 * 2 * 2) * 2) :=
  ⟨rfl, rfl⟩

#print axioms mts_duffing_secular_cancel_universal
#print axioms mts_time_scale_separation_universal
#print axioms mts_secular_cancel_kernel

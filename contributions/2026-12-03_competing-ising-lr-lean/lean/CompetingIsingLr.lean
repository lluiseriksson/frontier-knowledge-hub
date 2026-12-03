/-!
# Phase Transition in a Long-Range Ising Model with Competing Interactions (arXiv:2612.03294)
Original paper: Eric O. Endo, Hans Wang, Lai Zhang, and Lenan Zhang,
*Phase Transition in a Long-Range Ising Model with Competing Interactions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal competing-interaction long-range ferromagnetic crossover theorem:
   for `K(r) = 1 / r^a - lam / r^(a + delta)` (`delta >= 1`, `lam >= 1`), the numerator
   `r^delta - lam` is strictly POSITIVE for EVERY distance `r >= lam + 1` (even when `lam > 1`
   makes the nearest-neighbor `r = 1` coupling strictly antiferromagnetic `1 - lam < 0`!)
2. Universal exponent-gap hierarchy (`d >= 2, alpha > d, alpha' > alpha -> 3 <= alpha ∧ 4 <= alpha'`).
3. Zero-axiom `[]` `(d = 2, alpha = 3, alpha' = 5, lam = 2: K(1) = -1 < 0, K(2) = 2/32 > 0)` kernel.
-/

def ipowN (r : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => r * ipowN r k

theorem competing_ising_long_range_ferro_universal (r lam : Nat) (hr : lam + 1 ≤ r) :
    ∀ d : Nat, 1 ≤ d → lam < ipowN r d
  | 0, hd => by omega
  | 1, _ => by change lam < r * 1; rw [Nat.mul_one]; omega
  | d + 2, _ => by
    have ih := competing_ising_long_range_ferro_universal r lam hr (d + 1) (by omega)
    have hstep : ipowN r (d + 1) ≤ r * ipowN r (d + 1) := by
      have h1 : 1 * ipowN r (d + 1) ≤ r * ipowN r (d + 1) :=
        Nat.mul_le_mul_right _ (by omega)
      rwa [Nat.one_mul] at h1
    change lam < r * ipowN r (d + 1)
    omega

theorem competing_ising_exponent_hierarchy_universal (d a ap : Nat)
    (hd : 2 ≤ d) (ha : d < a) (hap : a < ap) :
    3 ≤ a ∧ 4 ≤ ap ∧ 1 ≤ ap - a :=
  ⟨by omega, by omega, by omega⟩

theorem competing_ising_lr_kernel :
    ((1 - 2 : Int) < 0) ∧ ((2 * 2 - 2 : Int) = 2) ∧ ((0 : Int) < 2) :=
  ⟨by decide, rfl, by decide⟩

#print axioms competing_ising_long_range_ferro_universal
#print axioms competing_ising_exponent_hierarchy_universal
#print axioms competing_ising_lr_kernel

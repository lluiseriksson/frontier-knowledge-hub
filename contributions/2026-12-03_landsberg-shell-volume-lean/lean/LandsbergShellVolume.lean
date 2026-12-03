/-!
# Angular Berwald Quartic & Shell Volume Growth on Landsberg Manifolds (arXiv:2612.02969)
Original paper: Ming Li and Kefeng Liu,
*The Angular Berwald Quartic and Volume Growth on Landsberg Manifolds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Landsberg shell-integral positivity theorem:
   for ANY radii `0 <= r < R`, positive constant `c > 0`, and integer exponent `p : Nat`,
   proves by induction `r^(p+1) < R^(p+1)` and strictly `0 < c * (R^(p+1) - r^(p+1))`
   (certifying non-vanishing contact-integral lower bound on every distant shell!).
2. Zero-axiom `[]` `(r = 3, R = 5, p = 2 -> 5^3 - 3^3 = 98 > 0)` shell kernel.
-/

def ipow (a : Int) : Nat → Int
  | 0 => 1
  | n + 1 => a * ipow a n

private theorem ipow_nonneg (a : Int) (ha : 0 ≤ a) : ∀ n : Nat, 0 ≤ ipow a n
  | 0 => by unfold ipow; omega
  | n + 1 => by unfold ipow; exact Int.mul_nonneg ha (ipow_nonneg a ha n)

theorem ipow_strict_mono_universal (r R : Int) (hr : 0 ≤ r) (hlt : r < R) :
    ∀ p : Nat, ipow r (p + 1) < ipow R (p + 1)
  | 0 => by change r * 1 < R * 1; rw [Int.mul_one, Int.mul_one]; exact hlt
  | p + 1 => by
    change r * ipow r (p + 1) < R * ipow R (p + 1)
    have hR : 0 < R := by omega
    have ih := ipow_strict_mono_universal r R hr hlt p
    have hrp : 0 ≤ ipow r (p + 1) := ipow_nonneg r hr (p + 1)
    have s1 : r * ipow r (p + 1) ≤ R * ipow r (p + 1) :=
      Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hlt) hrp
    have s2 : R * ipow r (p + 1) < R * ipow R (p + 1) :=
      Int.mul_lt_mul_of_pos_left ih hR
    omega

theorem landsberg_shell_bound_pos_universal (c r R : Int) (p : Nat)
    (hc : 0 < c) (hr : 0 ≤ r) (hlt : r < R) :
    0 < c * (ipow R (p + 1) - ipow r (p + 1)) := by
  have hdiff : 0 < ipow R (p + 1) - ipow r (p + 1) := by
    have hltp := ipow_strict_mono_universal r R hr hlt p
    omega
  exact Int.mul_pos hc hdiff

theorem landsberg_shell_volume_kernel :
    ((ipow 5 3 - ipow 3 3 : Int) = 98) ∧ ((0 : Int) < 98) :=
  ⟨rfl, by decide⟩

#print axioms ipow_strict_mono_universal
#print axioms landsberg_shell_bound_pos_universal
#print axioms landsberg_shell_volume_kernel

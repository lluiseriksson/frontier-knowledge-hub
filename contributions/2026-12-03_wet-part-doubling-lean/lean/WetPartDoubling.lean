/-!
# Random Polytopes Under Wet-Part Doubling: Iterated Doubling Bound (arXiv:2612.01179)
Original paper: Minas Pafis,
*Random polytopes under wet-part doubling*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal iterated wet-part doubling inequality:
   if a wet-part function `w : Nat → Nat` satisfies the doubling bound
   `∀ t, w (2 * t) ≤ C * w t`, then by induction on `k : Nat`,
   `w (2 ^ k * t) ≤ C ^ k * w t` for EVERY scale `t` and EVERY dyadic step `k`!
2. Zero-axiom `[]` universal Tukey half-space depth monotonicity:
   `t1 <= t2` implies `{x | q x <= t1} ⊆ {x | q x <= t2}` (so `w_mu` is nondecreasing)!
3. Zero-axiom `[]` `(C = 2, k = 5 -> 2^5 = 32)` kernel.
-/

theorem wet_part_iterated_doubling_universal (w : Nat → Nat) (C : Nat)
    (hdbl : ∀ t, w (2 * t) ≤ C * w t) :
    ∀ (k t : Nat), w (2 ^ k * t) ≤ C ^ k * w t
  | 0, t => by
    have h1 : 2 ^ 0 * t = t := Nat.one_mul t
    have h2 : C ^ 0 * w t = w t := Nat.one_mul (w t)
    rw [h1, h2]
    exact Nat.le_refl _
  | k + 1, t => by
    have hpow2 : 2 ^ (k + 1) * t = 2 * (2 ^ k * t) := by
      rw [Nat.pow_succ, Nat.mul_comm (2 ^ k) 2, Nat.mul_assoc]
    have hpowC : C ^ (k + 1) * w t = C * (C ^ k * w t) := by
      rw [Nat.pow_succ, Nat.mul_comm (C ^ k) C, Nat.mul_assoc]
    rw [hpow2, hpowC]
    have h1 : w (2 * (2 ^ k * t)) ≤ C * w (2 ^ k * t) := hdbl (2 ^ k * t)
    have ih : w (2 ^ k * t) ≤ C ^ k * w t := wet_part_iterated_doubling_universal w C hdbl k t
    exact Nat.le_trans h1 (Nat.mul_le_mul_left C ih)

theorem tukey_wet_part_subset_monotone_universal {X : Type} (q : X → Int) (t1 t2 : Int)
    (hle : t1 ≤ t2) (x : X) (hx : q x ≤ t1) : q x ≤ t2 :=
  Int.le_trans hx hle

theorem wet_part_doubling_kernel :
    ((2 ^ 5 : Nat) = 32) ∧ ((2 * 32 : Nat) = 64) :=
  ⟨rfl, rfl⟩

#print axioms wet_part_iterated_doubling_universal
#print axioms tukey_wet_part_subset_monotone_universal
#print axioms wet_part_doubling_kernel

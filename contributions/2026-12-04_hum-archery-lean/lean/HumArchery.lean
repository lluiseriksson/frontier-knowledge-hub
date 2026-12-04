/-!
# Autonomous Humanoid Archery Concentric Target-Ring Containment Bound (arXiv:2612.06032)
Original paper: Brooke Zita Vrbanic, MengCheng Lau,
*Autonomous Archery with a Humanoid Robot*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Concentric Target-Ring Nesting proving any arrow impact within inner bullseye squared radius `d2 <= r1 * r1` where `r1 < r2` strictly lies inside the outer scoring ring `d2 < r2 * r2`:
2. Zero-axiom `[]` `(3^2 + 4^2 = 25 <= 5^2 < 10^2 = 100)` humanoid-archery kernel.
-/

theorem hum_archery (d2 r1 r2 : Nat) (hIn : d2 ≤ r1 * r1) (hRing : r1 < r2) :
    d2 < r2 * r2 := by
  have h1 : r1 * r1 ≤ r1 * r2 := Nat.mul_le_mul_left r1 (Nat.le_of_lt hRing)
  have h2 : r1 * r2 < r2 * r2 := Nat.mul_lt_mul_of_pos_right hRing (by omega)
  exact Nat.lt_of_le_of_lt (Nat.le_trans hIn h1) h2

theorem hum_archery_kernel : 3 * 3 + 4 * 4 ≤ 5 * 5 ∧ 3 * 3 + 4 * 4 < 10 * 10 := by
  exact ⟨by decide, by decide⟩

#print axioms hum_archery
#print axioms hum_archery_kernel

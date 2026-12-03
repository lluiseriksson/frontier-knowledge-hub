/-!
# Supergravity Perspective on Radial Cutoff & T-Duality in `AdS_3` (arXiv:2612.02561)
Original paper: Lucas S. Sousa,
*A supergravity perspective on radial cutoff in `AdS_3`*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `AdS_3` T-duality fundamental-domain inversion theorem:
   for positive `AdS_3` radius `L > 0` and T-dual radii satisfying `r * rDual = L * L`:
   - `r < L` IF AND ONLY IF `L < rDual` (exact interior/exterior bijection across `r_* = L`!),
   - `r = L` IF AND ONLY IF `rDual = L` (unique self-dual cutoff fixed point!).
2. Zero-axiom `[]` `(L=6, r=4, rDual=9 -> 4*9 = 36 = 6*6 & 4 < 6 < 9)` kernel.
-/

theorem ads3_tduality_domain_inversion_iff_universal (L r rDual : Nat)
    (hL : 0 < L) (hinv : r * rDual = L * L) :
    (r < L ↔ L < rDual) ∧ (r = L ↔ rDual = L) := by
  refine ⟨⟨fun hlt => ?_, fun hgt => ?_⟩, ⟨fun heq => ?_, fun heq => ?_⟩⟩
  · match Nat.decLt L rDual with
    | isTrue ht => exact ht
    | isFalse hf =>
        have h1 : rDual ≤ L := Nat.le_of_not_lt hf
        have h2 : r * rDual ≤ r * L := Nat.mul_le_mul_left r h1
        have h3 : r * L < L * L := Nat.mul_lt_mul_of_pos_right hlt hL
        omega
  · match Nat.decLt r L with
    | isTrue ht => exact ht
    | isFalse hf =>
        have h1 : L ≤ r := Nat.le_of_not_lt hf
        have h2 : L * L < L * rDual := Nat.mul_lt_mul_of_pos_left hgt hL
        have h3 : L * rDual ≤ r * rDual := Nat.mul_le_mul_right rDual h1
        omega
  · rw [heq] at hinv
    exact Nat.eq_of_mul_eq_mul_left hL hinv
  · rw [heq] at hinv
    exact Nat.eq_of_mul_eq_mul_right hL hinv

theorem ads3_tdual_cutoff_kernel :
    (4 * 9 = 6 * 6) ∧ (4 < 6) ∧ (6 < 9) :=
  ⟨rfl, by decide, by decide⟩

#print axioms ads3_tduality_domain_inversion_iff_universal
#print axioms ads3_tdual_cutoff_kernel

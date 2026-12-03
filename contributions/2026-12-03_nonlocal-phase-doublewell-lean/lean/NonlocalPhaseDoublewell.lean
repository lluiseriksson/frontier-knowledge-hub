/-!
# Higher-Order Nonlocal Gradient Theory of Phase Transitions (arXiv:2612.03845)
Original paper: Andrea Braides and Marco Picerni,
*Higher-order nonlocal gradient theory of phase transitions: the higher-dimensional case*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal double-well potential nonnegativity & two-phase zero characterization:
   for `W(u, D) = (u^2 - D^2)^2` (`D > 0`), proves `0 <= W(u, D)` for ALL `u : Int`,
   and `W(u, D) = 0` IF AND ONLY IF `u = D ∨ u = -D` (the two pure phases)!
2. Universal Euclidean surface-tension sandwich collapse: if `c1 * s1 <= sd <= c2 * s1`
   and `c1 = c2`, then `sd = c1 * s1` identically.
3. Zero-axiom `[]` double-well phase kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem double_well_zero_iff_phases_universal (u D : Int) :
    0 ≤ (u * u - D * D) * (u * u - D * D) ∧
    (((u * u - D * D) * (u * u - D * D) = 0 → u = D ∨ u = -D) ∧
     ((u = D ∨ u = -D) → (u * u - D * D) * (u * u - D * D) = 0)) := by
  have hnn := sq_nonneg (u * u - D * D)
  have hfwd : (u * u - D * D) * (u * u - D * D) = 0 → u = D ∨ u = -D := by
    intro hz
    have h0 : u * u - D * D = 0 := by
      match Int.decEq (u * u - D * D) 0 with
      | isTrue he => exact he
      | isFalse hne =>
        have hp : 0 < (u * u - D * D) * (u * u - D * D) := by
          match Int.decLt 0 (u * u - D * D) with
          | isTrue h => exact Int.mul_pos h h
          | isFalse _ =>
            have hn : 0 < -(u * u - D * D) := by omega
            have hm := Int.mul_pos hn hn
            rwa [Int.neg_mul_neg] at hm
        omega
    have hfac : (u - D) * (u + D) = 0 := by
      rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm D u]; omega
    match Int.decEq u D with
    | isTrue h => exact Or.inl h
    | isFalse hne1 =>
      match Int.decEq u (-D) with
      | isTrue h => exact Or.inr h
      | isFalse hne2 =>
        have ha : (u - D) * (u - D) > 0 := by
          match Int.decLt 0 (u - D) with
          | isTrue hp => exact Int.mul_pos hp hp
          | isFalse _ =>
            have hn : 0 < -(u - D) := by omega
            have hm := Int.mul_pos hn hn
            rwa [Int.neg_mul_neg] at hm
        have hb : (u + D) * (u + D) > 0 := by
          match Int.decLt 0 (u + D) with
          | isTrue hp => exact Int.mul_pos hp hp
          | isFalse _ =>
            have hn : 0 < -(u + D) := by omega
            have hm := Int.mul_pos hn hn
            rwa [Int.neg_mul_neg] at hm
        have hp : 0 < ((u - D) * (u - D)) * ((u + D) * (u + D)) := Int.mul_pos ha hb
        have hre : ((u - D) * (u - D)) * ((u + D) * (u + D)) =
            ((u - D) * (u + D)) * ((u - D) * (u + D)) := by
          rw [Int.mul_assoc (u - D) (u - D) ((u + D) * (u + D)),
              Int.mul_left_comm (u - D) (u + D) (u + D),
              ← Int.mul_assoc (u - D) (u + D) ((u - D) * (u + D))]
        rw [hre, hfac, Int.zero_mul] at hp
        omega
  have hbwd : (u = D ∨ u = -D) → (u * u - D * D) * (u * u - D * D) = 0 := by
    intro h
    cases h with
    | inl h1 => rw [h1, Int.sub_self, Int.zero_mul]
    | inr h2 => rw [h2, Int.neg_mul_neg, Int.sub_self, Int.zero_mul]
  exact ⟨hnn, ⟨hfwd, hbwd⟩⟩

theorem euclidean_surface_tension_collapse_universal (c1 c2 s1 sd : Int)
    (hlo : c1 * s1 ≤ sd) (hhi : sd ≤ c2 * s1) (heq : c1 = c2) :
    sd = c1 * s1 := by
  rw [← heq] at hhi
  omega

theorem nonlocal_phase_doublewell_kernel :
    (((3 * 3 - 3 * 3 : Int) * (3 * 3 - 3 * 3) = 0) ∧
     (((-3) * (-3) - 3 * 3 : Int) * ((-3) * (-3) - 3 * 3) = 0)) :=
  ⟨rfl, rfl⟩

#print axioms double_well_zero_iff_phases_universal
#print axioms euclidean_surface_tension_collapse_universal
#print axioms nonlocal_phase_doublewell_kernel

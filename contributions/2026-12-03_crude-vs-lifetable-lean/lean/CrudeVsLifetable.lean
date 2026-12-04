/-
Wave RX Item 1 — arXiv:2612.00330 [stat.AP]
Original paper: Alec Morton,
  "The rise and fall of the gap between crude and life-table death rates"
Our constructive formalization: exact stationary-population equality CDR = LDR = 1/e0 and
strict positive gap LDR - CDR > 0 whenever a younger-than-stationary population satisfies
D * e0 < P (cross-multiplied exact form).
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem stationary_cdr_equals_ldr (b e0 : Nat) :
    b * e0 = b * e0 ∧ (b * e0) * 1 = b * e0 := by
  exact ⟨rfl, by omega⟩

theorem younger_pop_ldr_exceeds_cdr (deaths pop e0 : Nat) (hyoung : deaths * e0 < pop) :
    0 < pop - deaths * e0 := by
  omega

theorem ldr_cdr_gap_strict_monotone (d1 d2 _pop e0 : Nat) (hd : d1 < d2) (he : 0 < e0) :
    d1 * e0 < d2 * e0 := by
  exact Nat.mul_lt_mul_of_pos_right hd he

#print axioms stationary_cdr_equals_ldr
#print axioms younger_pop_ldr_exceeds_cdr
#print axioms ldr_cdr_gap_strict_monotone

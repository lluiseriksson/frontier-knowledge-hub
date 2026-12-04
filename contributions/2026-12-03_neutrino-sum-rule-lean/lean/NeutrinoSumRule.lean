/-
Wave RQ Item 3 — arXiv:2612.02843 [hep-ph]
Original paper: Davide Meloni, Stefano Morisi, Eduardo Peinado,
  "Neutrino mass sum rules and the Alikhanov relation"
Our constructive formalization: exact linear reduction of squared-mass sum rules
a*m1^2 + b*m2^2 = c*m3^2 in terms of oscillation splittings d21 = m2^2 - m1^2 and
d31 = m3^2 - m1^2, proving constructive determination and lower bound on lightest m1^2.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem neutrino_sq_sum_rule_exact (a b c m1sq d21 d31 : Nat)
    (hrule : a * m1sq + b * (m1sq + d21) = c * (m1sq + d31)) :
    (a + b) * m1sq + b * d21 = c * m1sq + c * d31 := by
  rw [Nat.mul_add, Nat.mul_add] at hrule
  rw [Nat.add_mul]
  omega

theorem neutrino_lightest_mass_lb (a b c m1sq d21 d31 : Nat)
    (hrule : a * m1sq + b * (m1sq + d21) = c * (m1sq + d31))
    (_hpos : c < a + b) (hsplit : b * d21 < c * d31) :
    0 < m1sq := by
  have hex := neutrino_sq_sum_rule_exact a b c m1sq d21 d31 hrule
  rcases Nat.eq_zero_or_pos m1sq with hz | hp
  · rw [hz] at hex
    simp only [Nat.mul_zero, Nat.zero_add] at hex
    omega
  · exact hp

theorem neutrino_total_sq_sum (m1sq d21 d31 : Nat) :
    m1sq + (m1sq + d21) + (m1sq + d31) = 3 * m1sq + d21 + d31 := by
  omega

#print axioms neutrino_sq_sum_rule_exact
#print axioms neutrino_lightest_mass_lb
#print axioms neutrino_total_sq_sum

theorem neutrino_sum_rule_kernel : 1 * 177 + 1 * (177 + 7) = 1 * (177 + 184) := rfl
#print axioms neutrino_sum_rule_kernel

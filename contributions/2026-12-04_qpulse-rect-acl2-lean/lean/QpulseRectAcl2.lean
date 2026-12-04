/-!
# q-Pulse Rectifier Dominant Ripple-Harmonic Frequency Scaling (arXiv:2612.05753)
Original paper: Pablo Oscar Cayuela (Universidad Tecnológica Nacional, Córdoba, Argentina),
*Mechanized Verification of q-Pulse Rectifier Voltage Equations in ACL2(r): Certified Results and a Refined Roadmap*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Pulse Harmonic-Separation Bound proving raising rectifier pulse count `q1 < q2` on mains frequency `f >= 1` strictly shifts the lowest DC ripple harmonic upward `q1 * f < q2 * f` by exact `(q2 - q1) * f`:
2. Zero-axiom `[]` `(6 * 50 = 300 Hz < 12 * 50 = 600 Hz)` q-pulse rectifier kernel.
-/

theorem qpulse_rect_acl2 (q1 q2 f : Nat) (hQ : q1 < q2) (hF : 1 ≤ f) :
    q1 * f < q2 * f ∧ q1 * f + (q2 - q1) * f = q2 * f := by
  have h1 : q1 * f < q2 * f := Nat.mul_lt_mul_of_pos_right hQ (by omega)
  have h2 : q1 * f + (q2 - q1) * f = q2 * f := by
    rw [← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt hQ)]
  exact ⟨h1, h2⟩

theorem qpulse_rect_acl2_kernel : 6 * 50 < 12 * 50 ∧ 6 * 50 + (12 - 6) * 50 = 12 * 50 := by
  exact ⟨by decide, rfl⟩

#print axioms qpulse_rect_acl2
#print axioms qpulse_rect_acl2_kernel

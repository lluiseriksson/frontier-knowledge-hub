/-!
# JeVLM System 1.5 Adaptive Compute Routing Enclosure and Savings (arXiv:2612.04177)
Original paper: Shihua Zhang, Haiquan Lu, Xinchao Wang,
*JeVLM: System 1.5 Made Easy for VLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal System 1.5 routing enclosure proving mixed fast/deliberative compute `a*c1 + (d - a)*c2` lies in `[d*c1, d*c2]` and saves exact `a*(c2 - c1)` over always-System-2:
2. Zero-axiom `[]` 70%-System-1 routing kernel.
-/

theorem jevlm_sys15_enclosure_and_savings (a d c1 c2 : Nat) (had : a ≤ d) (hc : c1 ≤ c2) :
    d * c1 ≤ a * c1 + (d - a) * c2 ∧ (a * c1 + (d - a) * c2) + a * (c2 - c1) = d * c2 := by
  have h1 : (d - a) * c1 ≤ (d - a) * c2 := Nat.mul_le_mul_left (d - a) hc
  have h2 : a * c1 + (d - a) * c1 = d * c1 := by
    rw [← Nat.add_mul]
    have hs : a + (d - a) = d := by omega
    rw [hs]
  have h3 : a * c1 + a * (c2 - c1) = a * c2 := by
    rw [← Nat.mul_add]
    have hs : c1 + (c2 - c1) = c2 := by omega
    rw [hs]
  have h4 : a * c2 + (d - a) * c2 = d * c2 := by
    rw [← Nat.add_mul]
    have hs : a + (d - a) = d := by omega
    rw [hs]
  exact ⟨by omega, by omega⟩

theorem jevlm_kernel : 10 * 10 ≤ 7 * 10 + 3 * 120 ∧ (7 * 10 + 3 * 120) + 7 * (120 - 10) = 10 * 120 := by
  exact ⟨by decide, rfl⟩

#print axioms jevlm_sys15_enclosure_and_savings
#print axioms jevlm_kernel

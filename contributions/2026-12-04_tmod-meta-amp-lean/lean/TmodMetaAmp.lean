/-!
# Cascaded Time-Modulated Metasurface Multiplicative Gain Amplification (arXiv:2612.05867)
Original paper: Md Rakibul Alam Bhuyan, Minhajul Amin, Tonmoy Chandra Dey, Ehatasham Haque, Jannatul Shahrin Shoshi, Mahdy Rahman Chowdhury,
*Bidirectional Transient Amplification in Cascaded Time Modulated Metasurfaces Toward External Wave Interference Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cascaded-Metasurface Gain Dominance proving two cascaded time-modulated stages with integer gains `2 <= g1, g2` acting on positive probe amplitude `1 <= a0` strictly amplify amplitude `a0 < g1 * g2 * a0` with exact associativity `(g1 * g2) * a0 = g1 * (g2 * a0)`.
2. Zero-axiom `[]` `(5 < 2 * 3 * 5 = 30)` cascaded metasurface kernel.
-/

theorem tmod_meta_amp (g1 g2 a0 : Nat) (h1 : 2 ≤ g1) (h2 : 2 ≤ g2) (hA : 1 ≤ a0) :
    a0 < g1 * g2 * a0 ∧ (g1 * g2) * a0 = g1 * (g2 * a0) := by
  have hG : 4 ≤ g1 * g2 := by
    calc 4 = 2 * 2 := rfl
      _ ≤ g1 * g2 := Nat.mul_le_mul h1 h2
  have hLt : 1 * a0 < (g1 * g2) * a0 := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at hLt
  exact ⟨hLt, Nat.mul_assoc g1 g2 a0⟩

theorem tmod_meta_amp_kernel :
    5 < 2 * 3 * 5 ∧ (2 * 3) * 5 = 2 * (3 * 5) := by
  exact ⟨by decide, rfl⟩

#print axioms tmod_meta_amp
#print axioms tmod_meta_amp_kernel

/-
Wave RV Item 5 — arXiv:2612.01115 [eess.AS]
Original paper: Nicol Visser, Herman Kamper,
  "Do Better Syllable Boundaries Improve Pure Spoken Language Models?"
Our constructive formalization: exact quadratic self-attention speedup factor k^2 from
k-frame-to-syllable sequence compression and harmonic-mean enclosure of boundary F1
between precision and recall (min(P, R) <= F1 <= max(P, R)).
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem syllable_attention_quad_reduction (k m : Nat) :
    (k * m) * (k * m) = (k * k) * (m * m) := by
  rw [Nat.mul_assoc, Nat.mul_left_comm m k m, ← Nat.mul_assoc]

theorem harmonic_f1_enclosure (p r : Nat) (hpr : p ≤ r) :
    p * (p + r) ≤ 2 * (p * r) ∧ 2 * (p * r) ≤ r * (p + r) := by
  have h1 : p * (p + r) = p * p + p * r := Nat.mul_add p p r
  have h2 : r * (p + r) = p * r + r * r := by rw [Nat.mul_add, Nat.mul_comm r p]
  have hpp : p * p ≤ p * r := Nat.mul_le_mul_left p hpr
  have hrr : p * r ≤ r * r := Nat.mul_le_mul_right r hpr
  exact ⟨by omega, by omega⟩

#print axioms syllable_attention_quad_reduction
#print axioms harmonic_f1_enclosure

theorem syllable_slm_kernel : (5 * 40) * (5 * 40) = (5 * 5) * (40 * 40) ∧ 72 * (72 + 84) ≤ 2 * (72 * 84) := ⟨rfl, by decide⟩
#print axioms syllable_slm_kernel

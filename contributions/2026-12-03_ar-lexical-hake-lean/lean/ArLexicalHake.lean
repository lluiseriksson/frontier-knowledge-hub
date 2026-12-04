/-!
# Augmented-Reality French Lexical Learning Hake Normalized-Gain Enclosure (arXiv:2612.01283)
Original paper: Soraya Refrafi, Badache Ismail,
*Augmented Reality for Lexical Learning in French as a Foreign Language: The Textbook Story as a Support for Interactive Reading in the Second Year of Middle School*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hake normalized-gain enclosure proving pre-to-post improvement (`p0 < p1 <= m`) satisfies `0 < p1 - p0 <= m - p0`, guaranteeing normalized gain lies strictly inside `(0, 1]`:
2. Zero-axiom `[]` AR-lexical Hake-gain kernel.
-/

theorem ar_lexical_hake_enclosure (p0 p1 m : Nat) (himp : p0 < p1) (hcap : p1 ≤ m) :
    0 < p1 - p0 ∧ p1 - p0 ≤ m - p0 := by
  exact ⟨by omega, by omega⟩

theorem ar_lexical_kernel : 0 < 18 - 12 ∧ 18 - 12 ≤ 20 - 12 := by
  exact ⟨by decide, by decide⟩

#print axioms ar_lexical_hake_enclosure
#print axioms ar_lexical_kernel

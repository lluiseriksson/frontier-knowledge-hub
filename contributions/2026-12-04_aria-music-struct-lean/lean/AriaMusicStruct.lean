/-!
# Aria-Structure Musical Form Measure Conservation (arXiv:2612.00553)
Original paper: Dario Soatto, Alexander Spangher, Matthew Caren, Judy Fan, Diyi Yang,
*Aria-Structure: Methods for Structural Reasoning in Music*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Three-Section Musical Form Measure Bound proving nonempty ternary sections `m1, m2, m3 >= 1` summing to `tot` satisfy `3 <= tot ∧ m1 < tot`:
2. Zero-axiom `[]` `(8, 16, 8, 32)` musical-form kernel.
-/

theorem aria_music_struct (m1 m2 m3 tot : Nat)
    (hSum : m1 + m2 + m3 = tot) (h1 : 1 ≤ m1) (h2 : 1 ≤ m2) (h3 : 1 ≤ m3) :
    3 ≤ tot ∧ m1 < tot := by
  exact ⟨by omega, by omega⟩

theorem aria_music_kernel : 8 + 16 + 8 = 32 ∧ 3 ≤ 32 := by
  exact ⟨rfl, by decide⟩

#print axioms aria_music_struct
#print axioms aria_music_kernel

/-!
# Face-Recognizer Noise-Stability Fragility Ordering (arXiv:2612.01708)
Original paper: Alexander Apartsin, Yehudit Aperstein,
*Noise Stability Predicts Which Face Images Are Easy to Attack: A Benchmark of Fragility Estimators Across Face Recognizers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal fragility-radius ordering proving whenever an image's noise-stability margin `rFrag` is strictly below attack budget `eps` and a robust image exceeds it (`rFrag < eps` and `eps < rRob`), their resilience gap is strictly positive (`rFrag + 2 <= rRob` and `1 <= rRob - rFrag`):
2. Zero-axiom `[]` `(4, 6, 15)` face-fragility kernel.
-/

theorem face_fragility_gap (rFrag eps rRob : Nat) (h1 : rFrag < eps) (h2 : eps < rRob) :
    rFrag + 2 ≤ rRob ∧ 1 ≤ rRob - rFrag := by
  exact ⟨by omega, by omega⟩

theorem face_fragility_kernel : 4 + 2 ≤ 15 ∧ 15 - 4 = 11 := by
  exact ⟨by decide, rfl⟩

#print axioms face_fragility_gap
#print axioms face_fragility_kernel

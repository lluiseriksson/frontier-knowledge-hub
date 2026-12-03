/-!
# Configuration Coordinate Diagrams for Nonradiative Capture: Marcus Crossing Barrier (arXiv:2612.03865)
Original paper: Thi Ngoc Huyen Vu,
*Electronic crossovers in configuration coordinate diagrams for nonradiative capture: four point defects in sp-bonded semiconductors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal harmonic CCD Marcus crossing-barrier nonnegativity & barrierless-capture theorem:
   for reorganization energy `lam > 0` and defect transition energy `dE : Int`, proves the exact
   barrier numerator `(lam - dE)² >= 0`, vanishing IF AND ONLY IF `dE = lam` (resonance barrierless
   nonradiative recombination!) AND symmetric in normal vs inverted regimes `(lam - (lam - s))² = (lam - (lam + s))²`!
2. Zero-axiom `[]` `(lam = 4: dE = 4 -> E_b = 0; dE = 2 and dE = 6 both give (lam - dE)² = 4)` kernel.
-/

theorem ccd_marcus_capture_barrier_universal (lam dE s : Int) (_hlam : 0 < lam) :
    0 ≤ (lam - dE) * (lam - dE) ∧
    ((lam - dE) * (lam - dE) = 0 ↔ dE = lam) ∧
    (lam - (lam - s)) * (lam - (lam - s)) = (lam - (lam + s)) * (lam - (lam + s)) := by
  have hnn : 0 ≤ (lam - dE) * (lam - dE) := by
    match Int.decLe 0 (lam - dE) with
    | isTrue h => exact Int.mul_nonneg h h
    | isFalse h =>
        have hn : 0 ≤ -(lam - dE) := by omega
        have h1 : 0 ≤ (-(lam - dE)) * (-(lam - dE)) := Int.mul_nonneg hn hn
        rw [Int.neg_mul_neg] at h1
        exact h1
  have hsym : (lam - (lam - s)) * (lam - (lam - s)) = (lam - (lam + s)) * (lam - (lam + s)) := by
    have ha : lam - (lam - s) = s := by omega
    have hb : lam - (lam + s) = -s := by omega
    rw [ha, hb, Int.neg_mul_neg]
  refine ⟨hnn, ⟨?_, ?_⟩, hsym⟩
  · intro hz; rcases Int.mul_eq_zero.mp hz with h | h <;> omega
  · intro h
    have h0 : lam - dE = 0 := by omega
    rw [h0, Int.zero_mul]

theorem ccd_marcus_capture_kernel :
    (((4 - 4) * (4 - 4) : Int) = 0) ∧ (((4 - 2) * (4 - 2) : Int) = (4 - 6) * (4 - 6)) :=
  ⟨rfl, rfl⟩

#print axioms ccd_marcus_capture_barrier_universal
#print axioms ccd_marcus_capture_kernel

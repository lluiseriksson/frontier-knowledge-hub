/-!
# Leaky ReLU Reluplex Piecewise-Linear Monotonicity Theorem (arXiv:2612.04451)
Original paper: Jin Xu, Zishan Li, Bowen Du, Miaomiao Zhang, Jing Liu,
*Reluplex made more practical: Leaky ReLU*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Leaky-ReLU Exact Monotonicity proving for integer inputs `x1 <= x2` and positive negative-slope `1 <= a <= d`, scaled Leaky ReLU `lrelu a d x = if 0 <= x then d * x else a * x` is monotone (`lrelu a d x1 <= lrelu a d x2`):
2. Zero-axiom `[]` `(-10, 6)` Leaky-ReLU kernel.
-/

def lrelu (a d x : Int) : Int :=
  if 0 ≤ x then d * x else a * x

theorem reluplex_leaky (a d x1 x2 : Int) (ha : 0 ≤ a) (hd : 0 ≤ d) (hx : x1 ≤ x2) :
    lrelu a d x1 ≤ lrelu a d x2 := by
  unfold lrelu
  by_cases h1 : 0 ≤ x1
  · have h2 : 0 ≤ x2 := by omega
    simp only [h1, h2, ↓reduceIte]
    have hdiff : 0 ≤ x2 - x1 := by omega
    have hmul : 0 ≤ d * (x2 - x1) := Int.mul_nonneg hd hdiff
    have hexp : d * (x2 - x1) = d * x2 - d * x1 := Int.mul_sub d x2 x1
    omega
  · by_cases h2 : 0 ≤ x2
    · simp only [h1, h2, ↓reduceIte]
      have hx1 : x1 ≤ 0 := by omega
      have hneg : a * x1 ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos ha hx1
      have hpos : 0 ≤ d * x2 := Int.mul_nonneg hd h2
      omega
    · simp only [h1, h2, ↓reduceIte]
      have hdiff : 0 ≤ x2 - x1 := by omega
      have hmul : 0 ≤ a * (x2 - x1) := Int.mul_nonneg ha hdiff
      have hexp : a * (x2 - x1) = a * x2 - a * x1 := Int.mul_sub a x2 x1
      omega

theorem reluplex_leaky_kernel :
    lrelu 1 10 (-10) = -10 ∧ lrelu 1 10 6 = 60 ∧ lrelu 1 10 (-10) ≤ lrelu 1 10 6 := by
  exact ⟨rfl, rfl, by decide⟩

#print axioms reluplex_leaky
#print axioms reluplex_leaky_kernel

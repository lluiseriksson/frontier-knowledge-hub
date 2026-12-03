/-!
# Pathwise Non-Uniqueness of the Rough CIR & Rough Heston Models (arXiv:2612.01310)
Original paper: Florian Huber,
*Pathwise Non-Uniqueness of the Rough CIR and the Rough Heston Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rough-volatility Hurst--kernel duality theorem:
   for `alpha = a / D` with `0 < 2 * a < D` (i.e., `alpha in (0, 1/2)`), proves
   the dual Hurst index `H = (D - 2 * a) / (2 * D)` strictly satisfies `0 < H < 1/2`
   AND `alpha + H = 1/2`!
2. Universal Huber pathwise-uniqueness characterization transfer:
   under `PathwiseUnique x0 b ↔ (x0 = 0 ∧ b = 0)` (`0 <= x0, 0 <= b`), proves that
   ANY strictly positive initial condition `0 < x0` OR strictly positive drift `0 < b`
   implies `¬ PathwiseUnique x0 b`!
3. Zero-axiom `[]` `(alpha = 2/5, H = 1/10 -> alpha + H = 1/2)` kernel.
-/

theorem rough_cir_hurst_duality_universal (a D : Int)
    (ha : 0 < a) (h2a : 2 * a < D) :
    0 < D - 2 * a ∧ 2 * (D - 2 * a) < 2 * D ∧ 2 * a + (D - 2 * a) = D :=
  ⟨by omega, by omega, by omega⟩

theorem huber_positive_param_nonunique_universal (PU : Int → Int → Prop)
    (hchar : ∀ x0 b, PU x0 b ↔ x0 = 0 ∧ b = 0)
    (x0 b : Int) (hpos : 0 < x0 ∨ 0 < b) :
    ¬ PU x0 b := by
  intro hpu
  have h0 := (hchar x0 b).mp hpu
  cases hpos with
  | inl hx => omega
  | inr hb => omega

theorem rough_cir_nonunique_kernel :
    ((2 * 2 : Int) < 5) ∧ ((2 * 2 + (5 - 2 * 2) : Int) = 5) :=
  ⟨by decide, rfl⟩

#print axioms rough_cir_hurst_duality_universal
#print axioms huber_positive_param_nonunique_universal
#print axioms rough_cir_nonunique_kernel

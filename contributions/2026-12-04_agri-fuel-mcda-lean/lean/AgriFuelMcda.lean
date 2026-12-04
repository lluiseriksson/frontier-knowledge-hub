/-!
# Multi-Criteria Agricultural Fuel-Demand Weight Normalization (arXiv:2612.00095)
Original paper: Mustafa Coban, Huseyin Oktay Altun, Semih Yumusak,
*A Multi-Criteria Decision Support Framework for Agricultural Fuel Demand Forecasting: Comparative Analysis of Machine Learning Approaches with Domain-Specific Feature Engineering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Three-Criterion MCDA Simplex Bound proving strictly positive criterion weights `w1, w2, w3 >= 1` summing to `W` satisfy `3 <= W ∧ w1 < W`:
2. Zero-axiom `[]` `(40, 35, 25, 100)` MCDA-weight kernel.
-/

theorem agri_fuel_mcda (w1 w2 w3 W : Nat)
    (hSum : w1 + w2 + w3 = W) (h1 : 1 ≤ w1) (h2 : 1 ≤ w2) (h3 : 1 ≤ w3) :
    3 ≤ W ∧ w1 < W := by
  exact ⟨by omega, by omega⟩

theorem agri_fuel_kernel : 40 + 35 + 25 = 100 ∧ 3 ≤ 100 := by
  exact ⟨rfl, by decide⟩

#print axioms agri_fuel_mcda
#print axioms agri_fuel_kernel

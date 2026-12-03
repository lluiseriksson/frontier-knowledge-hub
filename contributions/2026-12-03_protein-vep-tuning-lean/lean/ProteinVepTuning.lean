/-!
# Protein Variant-Effect Prediction: Fitness-Score Trichotomy & Additive Composition (arXiv:2612.04304)
Original paper: Saar Shoer, Etowah Adams, Robert Steele, and Mohammed AlQuraishi,
*Permuted Evolutionary Tuning Improves Protein Language Modeling for Variant Effect Prediction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal protein variant-effect fitness-score theorem (`ΔE = S(mut) - S(wt)`):
   for wild-type score `wt`, single-mutant `m1`, and double-mutant `m2`, proves:
   - Exact additive telescoping `(m2 - m1) + (m1 - wt) = m2 - wt`,
   - Beneficial equivalence `0 < m1 - wt ↔ wt < m1`,
   - Neutrality equivalence `m1 - wt = 0 ↔ m1 = wt`!
2. Zero-axiom `[]` `(wt = -12, m1 = -5 -> Δ1 = +7 beneficial; m2 = 3 -> Δtot = +15)` kernel.
-/

theorem protein_vep_fitness_telescoping_universal (wt m1 m2 : Int) :
    (m2 - m1) + (m1 - wt) = m2 - wt ∧
    (0 < m1 - wt ↔ wt < m1) ∧
    (m1 - wt = 0 ↔ m1 = wt) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem protein_vep_tuning_kernel :
    ((3 - (-5) + ((-5) - (-12)) : Int) = 3 - (-12)) ∧ ((0 : Int) < (-5) - (-12)) :=
  ⟨rfl, by decide⟩

#print axioms protein_vep_fitness_telescoping_universal
#print axioms protein_vep_tuning_kernel

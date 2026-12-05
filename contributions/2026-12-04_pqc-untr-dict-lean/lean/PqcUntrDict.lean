/-!
# Matched-Budget Quantum-Circuit Dictionary Evaluation Equality (arXiv:2612.06036)
Original paper: Ashley Stewart Morgan,
*Is training worth it? Matched-budget search over untrained circuits as a baseline for sparse dictionary learning with parameterized quantum-circuit atoms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Matched-Budget Fair Comparison proving when untrained random search (`nRand * cOne`) and trained PQC optimization (`nTrain * cOpt`) share identical circuit-evaluation budget `nRand * cOne = nTrain * cOpt`, having lower per-atom cost `cOne < cOpt` with `1 <= nTrain` strictly forces exploring more untrained atoms `nTrain < nRand`.
2. Zero-axiom `[]` `(200 * 1 = 10 * 20, 10 < 200)` matched-budget PQC kernel.
-/

theorem pqc_untr_dict (nRand cOne nTrain cOpt : Nat)
    (hBud : nRand * cOne = nTrain * cOpt) (hC : cOne < cOpt) (hT : 1 ≤ nTrain) :
    nTrain < nRand := by
  by_cases hLe : nRand ≤ nTrain
  · have h1 : nRand * cOne ≤ nTrain * cOne := Nat.mul_le_mul_right cOne hLe
    have h2 : nTrain * cOne < nTrain * cOpt := Nat.mul_lt_mul_of_pos_left hC (by omega)
    omega
  · omega

theorem pqc_untr_dict_kernel :
    200 * 1 = 10 * 20 ∧ 10 < 200 := by
  exact ⟨rfl, by decide⟩

#print axioms pqc_untr_dict
#print axioms pqc_untr_dict_kernel

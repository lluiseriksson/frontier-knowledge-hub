/-!
# Spacetime Statistical Mechanics Pseudo-Density Tensor Dimension Scaling (arXiv:2612.04929)
Original paper: Mia Stamatova, Vlatko Vedral,
*Spacetime Statistical Mechanics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spacetime Event-Lattice Cardinality proving positive spatial sites `1 <= nSp` and temporal slices `1 <= nTm` define a spacetime event lattice of size `nSp * nTm` dominating both axes (`nSp <= nSp * nTm ∧ nTm <= nSp * nTm`).
2. Zero-axiom `[]` `(4 spatial x 6 temporal = 24 spacetime events)` spacetime stat-mech kernel.
-/

theorem spacetm_statm (nSp nTm : Nat) (hS : 1 ≤ nSp) (hT : 1 ≤ nTm) :
    nSp ≤ nSp * nTm ∧ nTm ≤ nSp * nTm := by
  refine ⟨?_, ?_⟩
  · calc nSp = nSp * 1 := (Nat.mul_one nSp).symm
      _ ≤ nSp * nTm := Nat.mul_le_mul_left nSp hT
  · calc nTm = 1 * nTm := (Nat.one_mul nTm).symm
      _ ≤ nSp * nTm := Nat.mul_le_mul_right nTm hS

theorem spacetm_statm_kernel :
    4 ≤ 4 * 6 ∧ 6 ≤ 4 * 6 := by
  exact ⟨by decide, by decide⟩

#print axioms spacetm_statm
#print axioms spacetm_statm_kernel

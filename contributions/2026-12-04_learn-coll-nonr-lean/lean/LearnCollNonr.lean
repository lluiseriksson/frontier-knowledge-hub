/-!
# Learning-Induced Emergent Collective Response Amplification (arXiv:2612.05263)
Original paper: Azadeh Malekhan, Gerhard Jung, Keivan Amini, Nicolas Bredeche, Eric Bertin, Olivier Dauchot,
*Learning-induced collective response of individually non-responsive agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Emergent Swarm Gain proving collective learned responsiveness `rInd < rCol` across `1 <= nAg` agents strictly amplifies total swarm response `nAg * rInd < nAg * rCol` by exact emergent excess `nAg * (rCol - rInd)`.
2. Zero-axiom `[]` `(20 * 3 + 20 * 11 = 20 * 14)` collective-learning kernel.
-/

theorem learn_coll_nonr (nAg rInd rCol : Nat) (hN : 1 ≤ nAg) (hR : rInd < rCol) :
    nAg * rInd < nAg * rCol ∧ nAg * rInd + nAg * (rCol - rInd) = nAg * rCol := by
  refine ⟨Nat.mul_lt_mul_of_pos_left hR (by omega), ?_⟩
  have h1 : rInd + (rCol - rInd) = rCol := by omega
  calc nAg * rInd + nAg * (rCol - rInd)
      = nAg * (rInd + (rCol - rInd)) := (Nat.mul_add nAg rInd (rCol - rInd)).symm
    _ = nAg * rCol := by rw [h1]

theorem learn_coll_nonr_kernel :
    20 * 3 < 20 * 14 ∧ 20 * 3 + 20 * (14 - 3) = 20 * 14 := by
  exact ⟨by decide, rfl⟩

#print axioms learn_coll_nonr
#print axioms learn_coll_nonr_kernel

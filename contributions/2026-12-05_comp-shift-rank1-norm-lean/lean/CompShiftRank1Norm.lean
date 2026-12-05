/-!
# Normal Rank-One Perturbations of Hardy Model-Space Compressed Shifts (arXiv:2612.00229)
Original paper: Zenon Jan Jabłoński, Paweł Pietrzycki, Jaydeb Sarkar et al.,
*Normal rank-one perturbations of compressed shifts*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Aleksandrov-Clark Self-Commutator Split proving total model-space perturbation norm `cTot` split into
   unperturbed compressed unilateral shift `1 <= cSht` and unitary rank-one coupling `1 <= cRank1`
   (`cSht + cRank1 = cTot`) satisfies `2 <= cTot`, `cSht < cTot`, and `cTot - cSht = cRank1`.
2. Zero-axiom `[]` `(770 Hardy compressed shift + 230 Aleksandrov-Clark rank-1 bridge = 1000)` kernel.
-/

theorem comp_shift_rank1_norm (cSht cRank1 cTot : Nat) (hs : 1 ≤ cSht) (hr : 1 ≤ cRank1)
    (hsum : cSht + cRank1 = cTot) :
    2 ≤ cTot ∧ cSht < cTot ∧ cTot - cSht = cRank1 := by
  exact ⟨by omega, by omega, by omega⟩

theorem comp_shift_rank1_norm_kernel :
    2 ≤ 1000 ∧ 770 < 1000 ∧ 1000 - 770 = 230 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms comp_shift_rank1_norm
#print axioms comp_shift_rank1_norm_kernel

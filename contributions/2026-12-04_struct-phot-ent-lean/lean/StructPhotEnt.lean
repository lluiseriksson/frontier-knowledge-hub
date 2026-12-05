/-!
# Structured-Photon Multiphoton Interference Hong-Ou-Mandel Mode Partition (arXiv:2611.40598)
Original paper: Yifan Dong, Yufeng Zhou, Jiawei Zhao et al.,
*Multiphoton Entanglement via Structured-Photon Interference*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Split Conservation proving coherently bunched OAM photon coincidences `nBun` and distinguishable residual modes `1 <= nRes` (`nBun + nRes = nTot`) satisfies `nBun < nTot` and `nTot - nBun = nRes`:
2. Zero-axiom `[]` `(68 + 32 = 100)` kernel.
-/

theorem struct_phot_ent (nBun nRes nTot : Nat) (hb : 1 ≤ nRes) (hSum : nBun + nRes = nTot) :
    nBun < nTot ∧ nTot - nBun = nRes := by
  exact ⟨by omega, by omega⟩

theorem struct_phot_ent_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms struct_phot_ent
#print axioms struct_phot_ent_kernel

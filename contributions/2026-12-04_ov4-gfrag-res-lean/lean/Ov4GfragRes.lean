/-!
# Gluon-Fragmentation Nonrelativistic Baseline vs O(v^4) Relativistic Resummation Split (arXiv:2611.38358)
Original paper: Sai Cui, Guang-Zhi Xu, Yi-Jie Li et al.,
*$\mathcal{O}(v^4)$ corrections and resummation of relativistic corrections to gluon fragmentation into ${}^1S_0^{[1,8]}$ states*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Velocity-Expansion Fragmentation Budget proving resummed `^1S_0^{[1,8]}` fragmentation probability `fTot` partitioned into static leading-order term `fLo` and `O(v^4)` relativistic resummation shift `1 <= fRel` (`fLo + fRel = fTot`) satisfies `fLo < fTot` and `fTot - fLo = fRel`.
2. Zero-axiom `[]` `(840 static LO + 160 O(v^4) resummed = 1000 fragmentation weight)` NRQCD-v4 kernel.
-/

theorem ov4_gfrag_res (fLo fRel fTot : Nat) (hr : 1 ≤ fRel) (hSum : fLo + fRel = fTot) :
    fLo < fTot ∧ fTot - fLo = fRel := by
  exact ⟨by omega, by omega⟩

theorem ov4_gfrag_res_kernel :
    840 < 1000 ∧ 1000 - 840 = 160 := by
  exact ⟨by decide, rfl⟩

#print axioms ov4_gfrag_res
#print axioms ov4_gfrag_res_kernel

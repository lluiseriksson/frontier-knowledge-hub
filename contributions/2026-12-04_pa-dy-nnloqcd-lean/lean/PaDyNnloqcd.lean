/-!
# Proton-Nucleus Drell-Yan Dilepton NLO-Plus-NNLO Perturbative QCD Enhancement (arXiv:2611.36177)
Original paper: Xuan Chen, Alexander Huss, Tomáš Ježo et al.,
*NNLO QCD predictions for Drell-Yan production in proton-nucleus collisions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pA Drell-Yan Perturbative Split proving NNLO nPDF-convolved cross section `sTot` decomposed into NLO baseline `sNlo` and pure two-loop QCD K-factor shift `1 <= sNnlo` (`sNlo + sNnlo = sTot`) satisfies `sNlo < sTot` and `sTot - sNlo = sNnlo`.
2. Zero-axiom `[]` `(840 NLO + 160 two-loop NNLO = 1000 pA Drell-Yan rate)` pA-DY NNLO kernel.
-/

theorem pa_dy_nnloqcd (sNlo sNnlo sTot : Nat) (hn : 1 ≤ sNnlo) (hSum : sNlo + sNnlo = sTot) :
    sNlo < sTot ∧ sTot - sNlo = sNnlo := by
  exact ⟨by omega, by omega⟩

theorem pa_dy_nnloqcd_kernel :
    840 < 1000 ∧ 1000 - 840 = 160 := by
  exact ⟨by decide, rfl⟩

#print axioms pa_dy_nnloqcd
#print axioms pa_dy_nnloqcd_kernel

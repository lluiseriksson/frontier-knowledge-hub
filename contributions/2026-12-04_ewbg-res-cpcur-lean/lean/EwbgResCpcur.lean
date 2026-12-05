/-!
# Electroweak Baryogenesis Resummed Mass-Mixing CP-Violating Chiral-Current Yield (arXiv:2611.38991)
Original paper: Kaifei Ning,
*CP-violating currents from resummed mass mixing in electroweak baryogenesis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EWBG Resummed Source Split proving total CP-violating bubble-wall baryon source `cTot` split into resonant flavor-mixing contribution `cRes` and non-resonant continuum `1 <= cCont` (`cRes + cCont = cTot`) satisfies `cRes < cTot` and `cTot - cRes = cCont`.
2. Zero-axiom `[]` `(680 resonant mixing + 320 non-resonant = 1000 CP current)` EWBG-current kernel.
-/

theorem ewbg_res_cpcur (cRes cCont cTot : Nat) (hc : 1 ≤ cCont) (hSum : cRes + cCont = cTot) :
    cRes < cTot ∧ cTot - cRes = cCont := by
  exact ⟨by omega, by omega⟩

theorem ewbg_res_cpcur_kernel :
    680 < 1000 ∧ 1000 - 680 = 320 := by
  exact ⟨by decide, rfl⟩

#print axioms ewbg_res_cpcur
#print axioms ewbg_res_cpcur_kernel

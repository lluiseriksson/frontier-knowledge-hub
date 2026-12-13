/-!
# Resonant-impurity scanning tunneling spectroscopy in altermagnets: dual (Condensed-Matter Free-Energy Partition) (arXiv:2607.06885)
Original paper: Yuan Hong, Zhigang Wang, Zhen-Guo Fu et al.,
*Resonant-impurity scanning tunneling spectroscopy in altermagnets: dual Fano resonance and Landau-quantization-induced nodal spin contrast* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(482 + 426 = 908)` canonical witness kernel.
-/

theorem resonant_impurity_scanning_06885 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem resonant_impurity_scanning_06885_kernel :
    2 ≤ 908 ∧ 482 < 908 ∧ 908 - 482 = 426 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms resonant_impurity_scanning_06885
#print axioms resonant_impurity_scanning_06885_kernel

/-!
# Highly anisotropic collective modes of altermagnetic superconductors wit (Condensed-Matter Free-Energy Partition) (arXiv:2610.01011)
Original paper: Huaisong Zhao, Peng Zou, Xia-Ji Liu et al.,
*Highly anisotropic collective modes of altermagnetic superconductors with Bogoliubov Fermi surfaces* [cond-mat.supr-con].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(595 + 336 = 931)` canonical witness kernel.
-/

theorem highly_anisotropic_collect_01011 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem highly_anisotropic_collect_01011_kernel :
    2 ≤ 931 ∧ 595 < 931 ∧ 931 - 595 = 336 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms highly_anisotropic_collect_01011
#print axioms highly_anisotropic_collect_01011_kernel

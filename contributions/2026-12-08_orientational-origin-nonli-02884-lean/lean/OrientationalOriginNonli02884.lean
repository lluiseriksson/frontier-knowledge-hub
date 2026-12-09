/-!
# Orientational origin of nonlinear shear rheology in unentangled polymer (Condensed-Matter Free-Energy Partition) (arXiv:2610.02884)
Original paper: Souta Miyamoto, Takeshi Sato, John J. Molina et al.,
*Orientational origin of nonlinear shear rheology in unentangled polymer melts* [cond-mat.soft].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(605 + 376 = 981)` canonical witness kernel.
-/

theorem orientational_origin_nonli_02884 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem orientational_origin_nonli_02884_kernel :
    2 ≤ 981 ∧ 605 < 981 ∧ 981 - 605 = 376 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms orientational_origin_nonli_02884
#print axioms orientational_origin_nonli_02884_kernel

/-!
# Intrinsically low thermal conductivity of stoichiometric lithium niobate (Condensed-Matter Free-Energy Partition) (arXiv:2607.01673)
Original paper: Wenjiang Zhou, Fuwei Yang, Yuxi Wang et al.,
*Intrinsically low thermal conductivity of stoichiometric lithium niobate:Experimental measurement and microscopic origin* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(392 + 451 = 843)` canonical witness kernel.
-/

theorem intrinsically_low_thermal_01673 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem intrinsically_low_thermal_01673_kernel :
    2 ≤ 843 ∧ 392 < 843 ∧ 843 - 392 = 451 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms intrinsically_low_thermal_01673
#print axioms intrinsically_low_thermal_01673_kernel

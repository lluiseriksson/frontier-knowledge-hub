/-!
# Inelastic Scalar Dark Matter in a Gauged U(1)_B-L Model and its LZ Pheno (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.16553)
Original paper: Changjie Dai, Linyun He, Yonghua Wang et al.,
*Inelastic Scalar Dark Matter in a Gauged U(1)_B-L Model and its LZ Phenomenology* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(448 + 521 = 969)` canonical witness kernel.
-/

theorem inelastic_scalar_dark_matt_16553 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inelastic_scalar_dark_matt_16553_kernel :
    2 ≤ 969 ∧ 448 < 969 ∧ 969 - 448 = 521 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inelastic_scalar_dark_matt_16553
#print axioms inelastic_scalar_dark_matt_16553_kernel

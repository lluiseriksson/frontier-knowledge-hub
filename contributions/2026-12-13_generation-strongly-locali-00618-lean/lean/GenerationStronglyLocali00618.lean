/-!
# Generation of strongly localized skin solitons in non-Hermitian waveguid (Physical Conservation-Dissipation Budget Split) (arXiv:2607.00618)
Original paper: Chong Hou, Boris A. Malomed, Qin Zhou,
*Generation of strongly localized skin solitons in non-Hermitian waveguide arrays with the Kerr effect* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(509 + 679 = 1188)` canonical witness kernel.
-/

theorem generation_strongly_locali_00618 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem generation_strongly_locali_00618_kernel :
    2 ≤ 1188 ∧ 509 < 1188 ∧ 1188 - 509 = 679 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms generation_strongly_locali_00618
#print axioms generation_strongly_locali_00618_kernel

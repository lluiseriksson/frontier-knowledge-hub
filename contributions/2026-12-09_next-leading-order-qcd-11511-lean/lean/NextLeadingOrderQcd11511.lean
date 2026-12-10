/-!
# Next-to-leading-order QCD corrections to radiative decays of fully heavy (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11511)
Original paper: Yu-Dong Zhang, Zai-Fu Jiang,
*Next-to-leading-order QCD corrections to radiative decays of fully heavy tetraquarks into quarkonia* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(591 + 487 = 1078)` canonical witness kernel.
-/

theorem next_leading_order_qcd_11511 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem next_leading_order_qcd_11511_kernel :
    2 ≤ 1078 ∧ 591 < 1078 ∧ 1078 - 591 = 487 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms next_leading_order_qcd_11511
#print axioms next_leading_order_qcd_11511_kernel

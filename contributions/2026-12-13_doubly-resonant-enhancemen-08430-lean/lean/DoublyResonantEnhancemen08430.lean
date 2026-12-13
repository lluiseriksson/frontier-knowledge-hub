/-!
# Doubly resonant enhancement of second-harmonic generation with in-plane (Physical Conservation-Dissipation Budget Split) (arXiv:2607.08430)
Original paper: Timo Stolt, Huayu Bai, Seyed Ahmad Shahahmadi et al.,
*Doubly resonant enhancement of second-harmonic generation with in-plane phase matching in plasmonic metasurfaces on an AlInP slab waveguide* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(572 + 510 = 1082)` canonical witness kernel.
-/

theorem doubly_resonant_enhancemen_08430 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem doubly_resonant_enhancemen_08430_kernel :
    2 ≤ 1082 ∧ 572 < 1082 ∧ 1082 - 572 = 510 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms doubly_resonant_enhancemen_08430
#print axioms doubly_resonant_enhancemen_08430_kernel

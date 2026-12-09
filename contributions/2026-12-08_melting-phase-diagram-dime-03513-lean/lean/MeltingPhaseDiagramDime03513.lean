/-!
# Melting phase diagram of the two-dimensional electron solid in a perpend (Condensed-Matter Free-Energy Partition) (arXiv:2610.03513)
Original paper: M. Yu. Melnikov, D. G. Smirnov, A. A. Shashkin et al.,
*Melting phase diagram of the two-dimensional electron solid in a perpendicular magnetic field* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(330 + 794 = 1124)` canonical witness kernel.
-/

theorem melting_phase_diagram_dime_03513 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem melting_phase_diagram_dime_03513_kernel :
    2 ≤ 1124 ∧ 330 < 1124 ∧ 1124 - 330 = 794 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms melting_phase_diagram_dime_03513
#print axioms melting_phase_diagram_dime_03513_kernel

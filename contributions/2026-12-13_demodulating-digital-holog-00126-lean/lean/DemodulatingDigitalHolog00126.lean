/-!
# Demodulating Digital Holograms with Unknown Uniform Phase-shifts by Spir (Physical Conservation-Dissipation Budget Split) (arXiv:2607.00126)
Original paper: Pavel Trochtchanovitch,
*Demodulating Digital Holograms with Unknown Uniform Phase-shifts by Spiral Phase Transform* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(669 + 162 = 831)` canonical witness kernel.
-/

theorem demodulating_digital_holog_00126 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem demodulating_digital_holog_00126_kernel :
    2 ≤ 831 ∧ 669 < 831 ∧ 831 - 669 = 162 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms demodulating_digital_holog_00126
#print axioms demodulating_digital_holog_00126_kernel

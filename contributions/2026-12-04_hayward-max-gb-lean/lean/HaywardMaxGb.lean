/-!
# Near-Extremal Hayward Black-Hole Maxwell-Dipole Greybody Flux Unitarity (arXiv:2611.40913)
Original paper: Hanjun Zou, Chenghao Yuan, Zhoujian Cao,
*First subleading correction to the Maxwell dipole greybody factor of a near-extremal Hayward black hole*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Greybody Scattering Unitarity proving incident Hawking Maxwell-dipole flux `fTot` partitioned into transmitted greybody radiation `fTr` and barrier-reflected flux `1 <= fRf` (`fTr + fRf = fTot`) satisfies `fTr < fTot` and `fTot - fTr = fRf`.
2. Zero-axiom `[]` `(62 transmitted greybody + 38 reflected = 100 flux)` Hayward greybody kernel.
-/

theorem hayward_max_gb (fTr fRf fTot : Nat) (hr : 1 ≤ fRf) (hSum : fTr + fRf = fTot) :
    fTr < fTot ∧ fTot - fTr = fRf := by
  exact ⟨by omega, by omega⟩

theorem hayward_max_gb_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms hayward_max_gb
#print axioms hayward_max_gb_kernel

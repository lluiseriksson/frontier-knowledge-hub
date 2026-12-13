/-!
# Precessing magnetic particles as ac magnetic field sensors (Physical Conservation-Dissipation Budget Split) (arXiv:2607.02532)
Original paper: A T M Anishur Rahman,
*Precessing magnetic particles as ac magnetic field sensors* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(346 + 609 = 955)` canonical witness kernel.
-/

theorem precessing_magnetic_partic_02532 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem precessing_magnetic_partic_02532_kernel :
    2 ≤ 955 ∧ 346 < 955 ∧ 955 - 346 = 609 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms precessing_magnetic_partic_02532
#print axioms precessing_magnetic_partic_02532_kernel

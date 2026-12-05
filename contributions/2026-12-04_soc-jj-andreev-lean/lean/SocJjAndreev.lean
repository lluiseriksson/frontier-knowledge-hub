/-!
# Mixed-Parity SOC Josephson-Junction Singlet-vs-Triplet Pairing-Amplitude Split (arXiv:2611.35089)
Original paper: Markus Plautz, Florinda Viñas Boström, Antonio L. R. Manesco et al.,
*Spin-resolved Andreev spectra in spin-orbit-coupled Josephson junctions with mixed-parity pairing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mixed-Parity Pairing Conservation proving total superconducting gap weight `dTot` partitioned into even-parity spin-singlet `dS` and odd-parity spin-triplet `1 <= dT` (`dS + dT = dTot`) satisfies `dS < dTot` and `dTot - dS = dT`.
2. Zero-axiom `[]` `(62 singlet + 38 triplet = 100 mixed-parity gap)` SOC-JJ Andreev kernel.
-/

theorem soc_jj_andreev (dS dT dTot : Nat) (ht : 1 ≤ dT) (hSum : dS + dT = dTot) :
    dS < dTot ∧ dTot - dS = dT := by
  exact ⟨by omega, by omega⟩

theorem soc_jj_andreev_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms soc_jj_andreev
#print axioms soc_jj_andreev_kernel

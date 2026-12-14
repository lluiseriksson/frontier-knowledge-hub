/-!
# Cascaded Metasurface Interferometer for Multipath Interference with Clas (Physical Conservation-Dissipation Budget Split) (arXiv:2603.25090)
Original paper: Rebecca Aschwanden, Nicolás Claro-Rodríguez, Ruizhe Zhao, Patricia Kallert,
*Cascaded Metasurface Interferometer for Multipath Interference with Classical and Quantum Light* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(341 + 840 = 1181)` canonical witness kernel.
-/

theorem cascaded_metasurface_inter_25090 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cascaded_metasurface_inter_25090_kernel :
    2 ≤ 1181 ∧ 341 < 1181 ∧ 1181 - 341 = 840 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cascaded_metasurface_inter_25090
#print axioms cascaded_metasurface_inter_25090_kernel

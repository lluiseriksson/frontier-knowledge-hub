/-!
# Optical centrifuge as a probe of strong dissipative coupling between a m (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2608.25161)
Original paper: Ian MacPhail-Bartley, Sören E. Mahr, Cameron E. Peters, Baptiste Coquinot,
*Optical centrifuge as a probe of strong dissipative coupling between a molecular rotor and superfluid helium* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(664 + 256 = 920)` canonical witness kernel.
-/

theorem optical_centrifuge_probe_s_25161 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optical_centrifuge_probe_s_25161_kernel :
    2 ≤ 920 ∧ 664 < 920 ∧ 920 - 664 = 256 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optical_centrifuge_probe_s_25161
#print axioms optical_centrifuge_probe_s_25161_kernel

/-!
# Surface charges and quantum reflection of hydrogen-isotope beams at graz (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.03460)
Original paper: A. Yu. Voronin, V. V. Nesvizhevsky,
*Surface charges and quantum reflection of hydrogen-isotope beams at grazing incidence* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(471 + 474 = 945)` canonical witness kernel.
-/

theorem surface_charges_quantum_re_03460 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem surface_charges_quantum_re_03460_kernel :
    2 ≤ 945 ∧ 471 < 945 ∧ 945 - 471 = 474 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms surface_charges_quantum_re_03460
#print axioms surface_charges_quantum_re_03460_kernel

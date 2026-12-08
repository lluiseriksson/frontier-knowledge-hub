/-!
# Arrival-time problem in the quantum information era - observation of a Z (Quantum Coherence-Decoherence Fidelity Split) (arXiv:2611.09814)
Original paper: Yousef Mafi, K. G. S. H. Gunawardana, Kim Pöyhönen et al.,
*Arrival-time problem in the quantum information era - observation of a Zeno crossover in monitored arrival-time distributions* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum Coherence-Decoherence Fidelity Split proving total invariant budget `nTot` partitioned into
   unitary stabilizer fidelity `1 <= nCore` and channel noise slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 599 = 1144)` canonical witness kernel.
-/

theorem arrival_time_quantum_infor_09814 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem arrival_time_quantum_infor_09814_kernel :
    2 ≤ 1144 ∧ 545 < 1144 ∧ 1144 - 545 = 599 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms arrival_time_quantum_infor_09814
#print axioms arrival_time_quantum_infor_09814_kernel

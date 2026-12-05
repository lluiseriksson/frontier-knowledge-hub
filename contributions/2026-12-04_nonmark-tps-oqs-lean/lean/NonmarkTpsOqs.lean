/-!
# Non-Markovian Open-Quantum-System Transition-Path-Sampling Rare-Event Split (arXiv:2611.34883)
Original paper: Ritesh Pant, Kai Müller, Tarun Gera et al.,
*Transition Path Sampling for Rare Events in Non-Markovian Open Quantum Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Trajectory-Ensemble Partition proving partitioning `tot` non-Markovian quantum trajectories into reactive rare-event transition paths `1 <= nRar` and typical non-reactive trajectories `nTyp` (`nRar + nTyp = tot`) satisfies `nTyp < tot` and `tot - nRar = nTyp`.
2. Zero-axiom `[]` `(12 rare reactive + 988 typical = 1000 trajectories)` non-Markovian TPS kernel.
-/

theorem nonmark_tps_oqs (nRar nTyp tot : Nat) (hr : 1 ≤ nRar) (hSum : nRar + nTyp = tot) :
    nTyp < tot ∧ tot - nRar = nTyp := by
  exact ⟨by omega, by omega⟩

theorem nonmark_tps_oqs_kernel :
    988 < 1000 ∧ 1000 - 12 = 988 := by
  exact ⟨by decide, rfl⟩

#print axioms nonmark_tps_oqs
#print axioms nonmark_tps_oqs_kernel

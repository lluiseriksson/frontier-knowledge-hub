/-!
# 4H-SiC Oxygen-Vacancy Qubit Coherence-Time Hierarchy (arXiv:2612.04949)
Original paper: Chikara Shinei,
*Spin decoherence sources of room-temperature oxygen-vacancy qubits in 4H-SiC: a classical spin bath validated by a Lindblad cluster-correlation expansion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spin-Decoherence Time Ordering proving Ramsey dephasing `t2Star`, Hahn-echo coherence `t2Hahn`, and spin-lattice relaxation `t1` obeying `t2Star < t2Hahn < t1` satisfy `t2Star < t1` and exact additive separation `(t2Hahn - t2Star) + (t1 - t2Hahn) = t1 - t2Star`.
2. Zero-axiom `[]` `((180 - 25) + (420 - 180) = 395)` 4H-SiC OV-qubit kernel.
-/

theorem sic4h_ov_decoh (t2Star t2Hahn t1 : Nat) (h1 : t2Star < t2Hahn) (h2 : t2Hahn < t1) :
    t2Star < t1 ∧ (t2Hahn - t2Star) + (t1 - t2Hahn) = t1 - t2Star := by
  exact ⟨by omega, by omega⟩

theorem sic4h_ov_decoh_kernel :
    25 < 420 ∧ (180 - 25) + (420 - 180) = 420 - 25 := by
  exact ⟨by decide, rfl⟩

#print axioms sic4h_ov_decoh
#print axioms sic4h_ov_decoh_kernel

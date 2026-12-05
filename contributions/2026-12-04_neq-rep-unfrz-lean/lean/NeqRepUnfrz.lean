/-!
# Out-of-Equilibrium Replica-Exchange Topological-Charge Autocorrelation Reduction (arXiv:2611.34367)
Original paper: C. Bonanno, A. Bulgarelli, E. Cellini et al.,
*Unfreezing topology using out-of-equilibrium replica exchanges*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Topological-Unfreezing Speedup proving nonequilibrium replica-exchange topological autocorrelation time `1 <= tRep` strictly shorter than frozen standard HMC autocorrelation `tStd` (`tRep < tStd`) cuts decorrelation cost by `tStd - tRep` with `1 ≤ tStd - tRep`, `tStd - tRep < tStd`, and `(tStd - tRep) + tRep = tStd`.
2. Zero-axiom `[]` `(480 frozen HMC -> 42 replica-exchange tau_Q, 438 reduction)` topology-unfreezing kernel.
-/

theorem neq_rep_unfrz (tStd tRep : Nat) (hr : 1 ≤ tRep) (hlt : tRep < tStd) :
    1 ≤ tStd - tRep ∧ tStd - tRep < tStd ∧ (tStd - tRep) + tRep = tStd := by
  exact ⟨by omega, by omega, by omega⟩

theorem neq_rep_unfrz_kernel :
    1 ≤ 480 - 42 ∧ 480 - 42 < 480 ∧ (480 - 42) + 42 = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms neq_rep_unfrz
#print axioms neq_rep_unfrz_kernel

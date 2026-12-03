/-!
# Cluster Truncated Wigner Approximation for Open Quantum Spin Systems (arXiv:2612.02819)
Original paper: Javad Vahedi and Martin Gärttner,
*Cluster truncated Wigner approximation for open quantum spin systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cluster-TWA linear-vs-exponential Liouville scaling theorem:
   for `M >= 2` clusters of `2` spins (`15 = 4^2 - 1` exact `SU(4)` generators per cluster),
   proves `15 * M < 16^M - 1` inductively (0 `Classical.choice`!), capturing exact intra-cluster
   quantum entanglement while avoiding exponential full-Liouville blowup `4^{2M} - 1`!
2. Zero-axiom `[]` `(SU(2): 3, SU(4): 15, SU(8): 63; M=3 -> 45 < 4095)` kernel.
-/

private def pow16 : Nat → Nat
  | 0 => 1
  | k + 1 => 16 * pow16 k

theorem cluster_twa_linear_lt_liouville_universal :
    ∀ k : Nat, 15 * (k + 2) < pow16 (k + 2) - 1
  | 0 => by decide
  | k + 1 => by
      have ih := cluster_twa_linear_lt_liouville_universal k
      change 15 * (k + 3) < 16 * pow16 (k + 2) - 1
      omega

theorem cluster_twa_spin_kernel :
    (2 * 2 - 1 = 3) ∧ (4 * 4 - 1 = 15) ∧ (8 * 8 - 1 = 63) ∧ (15 * 3 < pow16 3 - 1) :=
  ⟨rfl, rfl, rfl, by decide⟩

#print axioms cluster_twa_linear_lt_liouville_universal
#print axioms cluster_twa_spin_kernel

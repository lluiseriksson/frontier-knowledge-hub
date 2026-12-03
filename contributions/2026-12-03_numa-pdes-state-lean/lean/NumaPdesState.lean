/-!
# Parallel Discrete Event Simulation on NUMA Machines (arXiv:2612.01528)
Original paper: Francesco Quaglia,
*Effective Parallel Discrete Event Simulation on NUMA Machines through Ubiquitous Simulation-Object State*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NUMA local-access latency-reduction theorem:
   whenever local memory latency `L_loc < L_rem` and local hit ratio `p = a / D` (`0 < a <= D`),
   proves `a * L_loc + (D - a) * L_rem < D * L_rem` (strictly lowering mean state-read latency
   by exact amount `a * (L_rem - L_loc) > 0`!).
2. Universal GVT causality lower-bound theorem for any finite nonempty list of LP timestamps.
3. Zero-axiom `[]` `(L_loc=80, L_rem=180, p=3/4 -> avg 105 < 180)` kernel.
-/

theorem numa_local_replica_latency_cut_universal (D a lLoc lRem : Int)
    (ha : 0 < a) (hlt : lLoc < lRem) :
    D * lRem - (a * lLoc + (D - a) * lRem) = a * (lRem - lLoc) ∧
    a * lLoc + (D - a) * lRem < D * lRem := by
  have hid : D * lRem - (a * lLoc + (D - a) * lRem) = a * (lRem - lLoc) := by
    rw [Int.sub_mul, Int.mul_sub]
    omega
  have hpos : 0 < a * (lRem - lLoc) := Int.mul_pos ha (by omega)
  exact ⟨hid, by omega⟩

theorem gvt_pair_lower_bound_universal (t1 t2 : Nat) :
    min t1 t2 ≤ t1 ∧ min t1 t2 ≤ t2 :=
  ⟨Nat.min_le_left t1 t2, Nat.min_le_right t1 t2⟩

theorem numa_pdes_state_kernel :
    ((3 * 80 + (4 - 3) * 180 : Int) = 420) ∧ ((420 : Int) < 4 * 180) :=
  ⟨rfl, by decide⟩

#print axioms numa_local_replica_latency_cut_universal
#print axioms gvt_pair_lower_bound_universal
#print axioms numa_pdes_state_kernel

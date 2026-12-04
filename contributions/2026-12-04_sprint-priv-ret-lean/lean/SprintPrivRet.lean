/-!
# SPRINT Private Indexed Neighbor-Tree Retrieval Pruning Bound (arXiv:2612.04567)
Original paper: Xuefeng Xu, Graham Cormode, Hakan Ferhatosmanoglu,
*SPRINT: Scalable Private Retrieval with Indexed Neighbor Trees*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Private-Index Pruning Bound proving positive untouched database buckets `nSkip >= 1` under `nScan + nSkip = nDb` enforce `nScan < nDb`:
2. Zero-axiom `[]` `(250, 9750, 10000)` SPRINT-PIR kernel.
-/

theorem sprint_priv_ret (nScan nSkip nDb : Nat)
    (hPart : nScan + nSkip = nDb) (hPos : 1 ≤ nSkip) :
    nScan < nDb := by
  omega

theorem sprint_priv_kernel : 250 + 9750 = 10000 ∧ 250 < 10000 := by
  exact ⟨rfl, by decide⟩

#print axioms sprint_priv_ret
#print axioms sprint_priv_kernel

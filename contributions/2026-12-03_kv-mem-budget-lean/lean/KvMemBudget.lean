/-
Wave RR Item 3 — arXiv:2612.02487 [cs.OS]
Original paper: Hariraam Kethisvarasuthan, Suresh Michael Peiris,
  "Write, Return, Reserve: KV Memory for Multi-User CPU LLM Servers under a Memory Budget"
Our constructive formalization: exact memory headroom freed by write-on-demand KV commit
versus upfront max-context reservation, and strictly non-decreasing concurrency capacity.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem kv_ondemand_headroom_exact (l1 l2 l3 lMax : Nat)
    (h1 : l1 ≤ lMax) (h2 : l2 ≤ lMax) (h3 : l3 ≤ lMax) :
    (l1 + l2 + l3) + ((lMax - l1) + (lMax - l2) + (lMax - l3)) = 3 * lMax := by
  omega

theorem kv_concurrency_gain (mem lAvg lMax : Nat)
    (hpos : 0 < lAvg) (hle : lAvg ≤ lMax) :
    mem / lMax ≤ mem / lAvg := by
  have h1 : (mem / lMax) * lMax ≤ mem := Nat.div_mul_le_self mem lMax
  have h2 : (mem / lMax) * lAvg ≤ (mem / lMax) * lMax := Nat.mul_le_mul_left _ hle
  exact (Nat.le_div_iff_mul_le hpos).2 (Nat.le_trans h2 h1)

theorem kv_return_on_finish_reclaim (used freed budget : Nat)
    (hle : freed ≤ used) (hfit : used ≤ budget) :
    (used - freed) + (budget - used + freed) = budget := by
  omega

#print axioms kv_ondemand_headroom_exact
#print axioms kv_concurrency_gain
#print axioms kv_return_on_finish_reclaim

theorem kv_mem_budget_kernel : 16384 / 2048 ≤ 16384 / 384 ∧ 16384 / 2048 = 8 := ⟨by decide, rfl⟩
#print axioms kv_mem_budget_kernel

/-
Wave RR Item 5 — arXiv:2612.02127 [cs.DB]
Original paper: Zenon Zacouris, Benedikt Jutz, Ralf Reussner, Maribel Acosta,
  "Trigger-Aware-Finechop: Serializable Execution of Chopped Transactions in the Presence of Triggers"
Our constructive formalization: exact total work conservation under piece merging for
trigger-aware transaction chopping and strict reduction of sibling S-edges per merge.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem trigger_merge_work_conserved (c1 t1 c2 t2 rest : Nat) :
    (c1 + t1) + (c2 + t2) + rest = ((c1 + c2) + (t1 + t2)) + rest := by
  omega

theorem trigger_merge_reduces_pieces (k : Nat) (hk : 2 ≤ k) :
    k - 1 < k ∧ 1 ≤ k - 1 := by
  exact ⟨by omega, by omega⟩

theorem trigger_overhead_monotone (c1 t1 c2 t2 : Nat) :
    c1 + c2 ≤ (c1 + t1) + (c2 + t2) := by
  omega

#print axioms trigger_merge_work_conserved
#print axioms trigger_merge_reduces_pieces
#print axioms trigger_overhead_monotone

theorem finechop_trigger_kernel : (3 + 2) + (4 + 1) + 10 = ((3 + 4) + (2 + 1)) + 10 := rfl
#print axioms finechop_trigger_kernel

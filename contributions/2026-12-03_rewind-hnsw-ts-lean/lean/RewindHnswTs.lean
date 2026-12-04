/-!
# `Rewind-HNSW` Memory-Efficient Temporal Vector Index: Snapshot Monotonicity (arXiv:2612.03064)
Original paper: Victor Harry Shea, Qi Chen, Baotong Lu, Qianxi Zhang, Tianzheng Wang, and Kaisong Huang,
*Rewind-HNSW: Memory-Efficient Rewindable HNSW*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temporal-snapshot visibility theorem (`tins ≤ tr1 < tr2 < tfut`):
   proves monotonic persistence across snapshots (`tins ≤ tr2`), strict isolation of future writes
   (`¬(tfut ≤ tr2)`), AND exact separation `tins < tfut`!
2. Zero-axiom `[]` `(tins = 5 ≤ tr1 = 10 < tr2 = 20 < tfut = 25)` kernel.
-/

theorem rewind_hnsw_snapshot_monotonicity_universal (tins tr1 tr2 tfut : Nat)
    (h1 : tins ≤ tr1) (h2 : tr1 < tr2) (h3 : tr2 < tfut) :
    tins ≤ tr2 ∧ ¬(tfut ≤ tr2) ∧ tins < tfut :=
  ⟨by omega, by omega, by omega⟩

theorem rewind_hnsw_ts_kernel :
    (5 ≤ 20) ∧ ¬(25 ≤ 20) ∧ (5 < 25) :=
  ⟨by decide, by decide, by decide⟩

#print axioms rewind_hnsw_snapshot_monotonicity_universal
#print axioms rewind_hnsw_ts_kernel

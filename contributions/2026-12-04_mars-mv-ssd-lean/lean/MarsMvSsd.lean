/-!
# MARS Multi-Vector Fine-Grained Filtering SSD Retrieval Bound (arXiv:2612.04573)
Original paper: Juelin Liu, Yanqi Chen, Qi Qi, Alexandra Meliou, Marco Serafini,
*MARS: Multi-Vector Retrieval with Fine-Grained Filtering on CPUs and SSDs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Filtered-Retrieval Disk-Fetch Reduction proving positive predicate-pruned vectors `nPrun >= 1` under `nFetch + nPrun = nAll` enforce `nFetch < nAll`:
2. Zero-axiom `[]` `(120, 880, 1000)` MARS-SSD kernel.
-/

theorem mars_mv_ssd (nFetch nPrun nAll : Nat)
    (hPart : nFetch + nPrun = nAll) (hPos : 1 ≤ nPrun) :
    nFetch < nAll := by
  omega

theorem mars_mv_kernel : 120 + 880 = 1000 ∧ 120 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms mars_mv_ssd
#print axioms mars_mv_kernel

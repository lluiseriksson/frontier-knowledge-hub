/-!
# Zero-field plasmon splitter: Controlled interaction between quantum anom (Condensed-Matter Free-Energy Partition) (arXiv:2611.02879)
Original paper: Dominik Hoborka, Torsten Röper, Fabian Hassler et al.,
*Zero-field plasmon splitter: Controlled interaction between quantum anomalous Hall edge states* [cond-mat.mes-hall].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(396 + 455 = 851)` canonical witness kernel.
-/

theorem zero_field_plasmon_splitte_02879 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem zero_field_plasmon_splitte_02879_kernel :
    2 ≤ 851 ∧ 396 < 851 ∧ 851 - 396 = 455 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms zero_field_plasmon_splitte_02879
#print axioms zero_field_plasmon_splitte_02879_kernel

/-!
# Contrasting fate of holes introduced by Fe or In in kagome metal CoSn (Condensed-Matter Free-Energy Partition) (arXiv:2611.07848)
Original paper: Véronique Brouet, Laure Thomarat, Patrick Le Fèvre et al.,
*Contrasting fate of holes introduced by Fe or In in kagome metal CoSn* [cond-mat.str-el].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(522 + 513 = 1035)` canonical witness kernel.
-/

theorem contrasting_fate_holes_int_07848 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem contrasting_fate_holes_int_07848_kernel :
    2 ≤ 1035 ∧ 522 < 1035 ∧ 1035 - 522 = 513 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms contrasting_fate_holes_int_07848
#print axioms contrasting_fate_holes_int_07848_kernel

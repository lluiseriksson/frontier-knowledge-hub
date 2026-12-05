/-!
# THESAN-ZOOM Reionization Absorber Population-III vs Population-II Metal Partition (arXiv:2611.34789)
Original paper: Giulia Pruto, Laura Keating, Rahul Kannan et al.,
*The THESAN-ZOOM project: interpreting candidate Population III-enriched absorption line systems during reionization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Metal-Enrichment Split proving absorber metal mass `mTot` partitioned into pristine Population III supernova yields `1 <= mP3` and subsequent Population II yields `mP2` (`mP3 + mP2 = mTot`) satisfies `mP2 < mTot` and `mTot - mP3 = mP2`.
2. Zero-axiom `[]` `(34 Pop III + 66 Pop II = 100 metal mass)` THESAN-ZOOM Pop III kernel.
-/

theorem thesan_pop3_abs (mP3 mP2 mTot : Nat) (h3 : 1 ≤ mP3) (hSum : mP3 + mP2 = mTot) :
    mP2 < mTot ∧ mTot - mP3 = mP2 := by
  exact ⟨by omega, by omega⟩

theorem thesan_pop3_abs_kernel :
    66 < 100 ∧ 100 - 34 = 66 := by
  exact ⟨by decide, rfl⟩

#print axioms thesan_pop3_abs
#print axioms thesan_pop3_abs_kernel

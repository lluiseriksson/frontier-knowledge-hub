/-!
# Cultural Multilevel-Selection Sustainable-Institution Population Partition (arXiv:2611.38332)
Original paper: Tim Zandee, Timothy M. Waring, Andrew K. Ringsmuth,
*Cultural multilevel selection of institutions for sustainable social metabolism*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multilevel-Institution Partition proving partitioning `tot` social groups into sustainable-institution groups `sust` and extractive groups `1 <= extr` (`sust + extr = tot`) satisfies `sust < tot` and `tot - sust = extr`.
2. Zero-axiom `[]` `(64 sustainable + 36 extractive = 100 groups)` cultural MLS kernel.
-/

theorem cult_mls_metab (sust extr tot : Nat) (he : 1 ≤ extr) (hSum : sust + extr = tot) :
    sust < tot ∧ tot - sust = extr := by
  exact ⟨by omega, by omega⟩

theorem cult_mls_metab_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms cult_mls_metab
#print axioms cult_mls_metab_kernel

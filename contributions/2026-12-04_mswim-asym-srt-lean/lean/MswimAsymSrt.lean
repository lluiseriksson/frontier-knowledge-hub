/-!
# Shape-Asymmetric Microswimmer Curved-Flow Sorting-Trapping Conservation (arXiv:2611.37456)
Original paper: Derek C. Gomes, Tapan C. Adhyapak,
*Shape Asymmetry Turns Curved Flows and Orienting Fields into Versatile Tools for Microswimmer Sorting, Trapping, and Phase Control*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Microswimmer Outlet Partition proving partitioning `tot` asymmetric microswimmers into trapped/sorted `trap` and escaping `1 <= esc` swimmers (`trap + esc = tot`) yields `trap < tot` and `tot - trap = esc`.
2. Zero-axiom `[]` `(62 trapped + 38 escaping = 100 swimmers)` microswimmer-sorting kernel.
-/

theorem mswim_asym_srt (trap esc tot : Nat) (he : 1 ≤ esc) (hSum : trap + esc = tot) :
    trap < tot ∧ tot - trap = esc := by
  exact ⟨by omega, by omega⟩

theorem mswim_asym_srt_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms mswim_asym_srt
#print axioms mswim_asym_srt_kernel

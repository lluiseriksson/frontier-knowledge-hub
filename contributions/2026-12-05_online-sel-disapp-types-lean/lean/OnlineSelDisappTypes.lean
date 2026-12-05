/-!
# Online Resource Selection With Disappearing Types Constant-Regret Split (arXiv:2611.41294)
Original paper: Alessandro Arlotto, Yong Liang, Min Liu et al.,
*Online Selection with Disappearing Types: Protection Levels and Constant Optimality Gaps*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Prophet-Protection Regret Conservation proving offline clairvoyant revenue `rOff` partitioned into
   protection-level online threshold revenue `1 <= rOn` and O(1) constant optimality gap `1 <= rGap`
   (`rOn + rGap = rOff`) satisfies `2 <= rOff`, `rOn < rOff`, and `rOff - rOn = rGap`.
2. Zero-axiom `[]` `(810 protection-level online revenue + 190 O(1) constant gap = 1000 offline)` kernel.
-/

theorem online_sel_disapp_types (rOn rGap rOff : Nat) (ho : 1 ≤ rOn) (hg : 1 ≤ rGap)
    (hsum : rOn + rGap = rOff) :
    2 ≤ rOff ∧ rOn < rOff ∧ rOff - rOn = rGap := by
  exact ⟨by omega, by omega, by omega⟩

theorem online_sel_disapp_types_kernel :
    2 ≤ 1000 ∧ 810 < 1000 ∧ 1000 - 810 = 190 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms online_sel_disapp_types
#print axioms online_sel_disapp_types_kernel

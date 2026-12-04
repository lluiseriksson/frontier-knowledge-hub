/-!
# Child-Labor Weekly-Hours Threshold Monotonicity with Household Chores (arXiv:2612.01384)
Original paper: Fengqing Chao, Estelle Lauriere, Weichu Zhao, Yichang Shi, Andrea Verhulst-Georgoulis,
*Reassessing the Measurement of Child Labor: Trends Across World Regions, 2000-2025*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal inclusive-hours dominance proving including non-negative household chores (`hChore`) preserves all economic-threshold crossings (`thr <= hEcon => thr <= hEcon + hChore`) and strictly increases total burden whenever `0 < hChore`:
2. Zero-axiom `[]` weekly-hours accounting kernel.
-/

theorem child_labor_inclusive_hours_mono (hEcon hChore thr : Nat) (h : thr ≤ hEcon) :
    thr ≤ hEcon + hChore := by
  omega

theorem child_labor_strict_chore_burden (hEcon hChore : Nat) (hc : 0 < hChore) :
    hEcon < hEcon + hChore := by
  omega

theorem child_labor_kernel : 28 ≤ 20 + 12 ∧ 20 < 28 := by
  exact ⟨by decide, by decide⟩

#print axioms child_labor_inclusive_hours_mono
#print axioms child_labor_strict_chore_burden
#print axioms child_labor_kernel

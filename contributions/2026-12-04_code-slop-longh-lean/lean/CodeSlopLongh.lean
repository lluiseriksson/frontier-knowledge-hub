/-!
# Long-Horizon Coding-Agent Clean-vs-Slop LOC Overhead Partition (arXiv:2612.01914)
Original paper: Shubham Gandhi, Shyam Agarwal, Nachiket Kotalwar, Atharva Naik,
*Evaluating Code Slop in Long-Horizon Coding Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal codebase-bloat conservation proving positive redundant code slop (`1 <= locSlop`) inside total generated code (`locClean + locSlop = locTot`) inflates total LOC strictly above essential clean code (`locClean < locTot`):
2. Zero-axiom `[]` `(620, 180, 800)` code-slop kernel.
-/

theorem code_slop_loc_bloat (locClean locSlop locTot : Nat) (hsum : locClean + locSlop = locTot) (hs : 1 ≤ locSlop) :
    locClean < locTot ∧ locSlop = locTot - locClean := by
  exact ⟨by omega, by omega⟩

theorem code_slop_kernel : 620 + 180 = 800 := by
  rfl

#print axioms code_slop_loc_bloat
#print axioms code_slop_kernel

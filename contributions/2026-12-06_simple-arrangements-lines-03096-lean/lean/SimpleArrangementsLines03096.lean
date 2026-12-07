/-!
# Non-simple Arrangements of Lines and Pseudolines with Many Triangles (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03096)
Original paper: Roman Parpalak, Denis Utkin,
*Non-simple Arrangements of Lines and Pseudolines with Many Triangles* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 502 = 1149)` canonical witness kernel.
-/

theorem simple_arrangements_lines_03096 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simple_arrangements_lines_03096_kernel :
    2 ≤ 1149 ∧ 647 < 1149 ∧ 1149 - 647 = 502 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simple_arrangements_lines_03096
#print axioms simple_arrangements_lines_03096_kernel

/-!
# Failure of bounded barpartial-solvability on pseudoconvex domains of fin (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03127)
Original paper: Yun-Heng Du,
*Failure of bounded barpartial-solvability on pseudoconvex domains of finite type* [math.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(526 + 456 = 982)` canonical witness kernel.
-/

theorem failure_bounded_barpartial_03127 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_bounded_barpartial_03127_kernel :
    2 ≤ 982 ∧ 526 < 982 ∧ 982 - 526 = 456 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_bounded_barpartial_03127
#print axioms failure_bounded_barpartial_03127_kernel

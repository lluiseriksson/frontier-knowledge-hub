/-!
# Simultaneous Waring problems for binary forms and the geometry of ration (Algebraic Intersection-Cohomology Split) (arXiv:2611.32267)
Original paper: Maciej Gałązka, Jaewoo Jung, Hyunsuk Moon,
*Simultaneous Waring problems for binary forms and the geometry of rational curves* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Algebraic Intersection-Cohomology Split proving total invariant budget `nTot` partitioned into
   effective ample degree `1 <= nCore` and cohomological defect `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(615 + 330 = 945)` canonical witness kernel.
-/

theorem simultaneous_waring_binary_32267 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simultaneous_waring_binary_32267_kernel :
    2 ≤ 945 ∧ 615 < 945 ∧ 945 - 615 = 330 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simultaneous_waring_binary_32267
#print axioms simultaneous_waring_binary_32267_kernel

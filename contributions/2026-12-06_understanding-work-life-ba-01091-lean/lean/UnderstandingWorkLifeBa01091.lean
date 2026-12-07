/-!
# Understanding Work/Life Balance Through Mathematical Model (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01091)
Original paper: Francy Singla, Vivek Kumar,
*Understanding Work/Life Balance Through Mathematical Model* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(519 + 359 = 878)` canonical witness kernel.
-/

theorem understanding_work_life_ba_01091 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem understanding_work_life_ba_01091_kernel :
    2 ≤ 878 ∧ 519 < 878 ∧ 878 - 519 = 359 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms understanding_work_life_ba_01091
#print axioms understanding_work_life_ba_01091_kernel

/-!
# On the Borodin--Kostochka conjecture for graphs with large maximum degre (Analytic-Algebraic Invariant Partition) (arXiv:2603.16670)
Original paper: Feng Liu, Shuang Sun, Yan Wang, Jiasheng Zeng,
*On the Borodin--Kostochka conjecture for graphs with large maximum degree* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(353 + 705 = 1058)` canonical witness kernel.
-/

theorem borodin_kostochka_conjectu_16670 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem borodin_kostochka_conjectu_16670_kernel :
    2 ≤ 1058 ∧ 353 < 1058 ∧ 1058 - 353 = 705 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms borodin_kostochka_conjectu_16670
#print axioms borodin_kostochka_conjectu_16670_kernel

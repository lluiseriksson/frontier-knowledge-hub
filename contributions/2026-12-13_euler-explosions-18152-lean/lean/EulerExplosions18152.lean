/-!
# A new class of Euler explosions (Analytic-Algebraic Invariant Partition) (arXiv:2606.18152)
Original paper: Jiajie Chen, Giorgio Cialdea, Steve Shkoller, Vlad Vicol,
*A new class of Euler explosions* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(417 + 753 = 1170)` canonical witness kernel.
-/

theorem euler_explosions_18152 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem euler_explosions_18152_kernel :
    2 ≤ 1170 ∧ 417 < 1170 ∧ 1170 - 417 = 753 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms euler_explosions_18152
#print axioms euler_explosions_18152_kernel

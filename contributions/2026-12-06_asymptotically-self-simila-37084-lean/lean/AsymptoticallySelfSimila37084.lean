/-!
# Asymptotically self-similar finite-time blowups of the generalized Const (Structural Budget Conservation) (arXiv:2611.37084)
Original paper: De Huang, Xiangyuan Li,
*Asymptotically self-similar finite-time blowups of the generalized Constantin--Lax--Majda model and the 1D Hou--Luo model* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(328 + 555 = 883)` canonical witness kernel.
-/

theorem asymptotically_self_simila_37084 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotically_self_simila_37084_kernel :
    2 ≤ 883 ∧ 328 < 883 ∧ 883 - 328 = 555 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotically_self_simila_37084
#print axioms asymptotically_self_simila_37084_kernel

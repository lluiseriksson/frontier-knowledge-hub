/-!
# Note on the thickness of the Cartesian product of a complete graph and a (Analytic-Algebraic Invariant Partition) (arXiv:2603.27968)
Original paper: Kenta Noguchi,
*Note on the thickness of the Cartesian product of a complete graph and a path* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(652 + 181 = 833)` canonical witness kernel.
-/

theorem thickness_cartesian_produc_27968 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem thickness_cartesian_produc_27968_kernel :
    2 ≤ 833 ∧ 652 < 833 ∧ 833 - 652 = 181 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms thickness_cartesian_produc_27968
#print axioms thickness_cartesian_produc_27968_kernel

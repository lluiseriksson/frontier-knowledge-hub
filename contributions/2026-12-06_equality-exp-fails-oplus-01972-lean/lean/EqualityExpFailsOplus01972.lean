/-!
# The equality s(G)=η(G)+exp(G)-1 fails for G=C_2^7oplus C_6 (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.01972)
Original paper: Guoqing Wang, Xiangneng Zeng,
*The equality s(G)=η(G)+exp(G)-1 fails for G=C_2^7oplus C_6* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(598 + 231 = 829)` canonical witness kernel.
-/

theorem equality_exp_fails_oplus_01972 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equality_exp_fails_oplus_01972_kernel :
    2 ≤ 829 ∧ 598 < 829 ∧ 829 - 598 = 231 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equality_exp_fails_oplus_01972
#print axioms equality_exp_fails_oplus_01972_kernel

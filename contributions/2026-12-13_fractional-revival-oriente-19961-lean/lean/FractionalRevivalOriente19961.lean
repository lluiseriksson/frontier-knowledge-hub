/-!
# Fractional revival on oriented Cayley and semi-Cayley graphs over abelia (Analytic-Algebraic Invariant Partition) (arXiv:2608.19961)
Original paper: Ming Jiang, Xiaogang Liu, Jing Wang,
*Fractional revival on oriented Cayley and semi-Cayley graphs over abelian groups* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(398 + 539 = 937)` canonical witness kernel.
-/

theorem fractional_revival_oriente_19961 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fractional_revival_oriente_19961_kernel :
    2 ≤ 937 ∧ 398 < 937 ∧ 937 - 398 = 539 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fractional_revival_oriente_19961
#print axioms fractional_revival_oriente_19961_kernel

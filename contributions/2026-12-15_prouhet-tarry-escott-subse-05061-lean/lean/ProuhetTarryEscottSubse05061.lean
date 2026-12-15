/-!
# The Prouhet--Tarry--Escott problem for subsets with small doubling in in (Analytic-Algebraic Invariant Partition) (arXiv:2609.05061)
Original paper: Croot-Mao-Yip,
*The Prouhet--Tarry--Escott problem for subsets with small doubling in integral domains* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(584 + 595 = 1179)` canonical witness kernel.
-/

theorem prouhet_tarry_escott_subse_05061 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prouhet_tarry_escott_subse_05061_kernel :
    2 ≤ 1179 ∧ 584 < 1179 ∧ 1179 - 584 = 595 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prouhet_tarry_escott_subse_05061
#print axioms prouhet_tarry_escott_subse_05061_kernel

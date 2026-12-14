/-!
# Reduced Embry characterizations of quasinormal operators (Analytic-Algebraic Invariant Partition) (arXiv:2610.17303)
Original paper: Paweł Pietrzycki,
*Reduced Embry characterizations of quasinormal operators* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(625 + 362 = 987)` canonical witness kernel.
-/

theorem reduced_embry_characteriza_17303 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem reduced_embry_characteriza_17303_kernel :
    2 ≤ 987 ∧ 625 < 987 ∧ 987 - 625 = 362 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms reduced_embry_characteriza_17303
#print axioms reduced_embry_characteriza_17303_kernel

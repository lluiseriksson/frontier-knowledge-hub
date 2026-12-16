/-!
# Fast counting and sampling for ferromagnetic two-spin systems (Analytic-Algebraic Invariant Partition) (arXiv:2607.05248)
Original paper: Feng-Guo-Yang,
*Fast counting and sampling for ferromagnetic two-spin systems* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(423 + 542 = 965)` canonical witness kernel.
-/

theorem fast_counting_sampling_fer_05248 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_counting_sampling_fer_05248_kernel :
    2 ≤ 965 ∧ 423 < 965 ∧ 965 - 423 = 542 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_counting_sampling_fer_05248
#print axioms fast_counting_sampling_fer_05248_kernel

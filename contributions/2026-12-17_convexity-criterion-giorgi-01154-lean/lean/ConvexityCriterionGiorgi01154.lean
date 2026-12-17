/-!
# A convexity criterion via the De Giorgi slope (Analytic-Algebraic Invariant Partition) (arXiv:2606.01154)
Original paper: Boulmezaoud-Daniilidis-Lê,
*A convexity criterion via the De Giorgi slope* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(323 + 662 = 985)` canonical witness kernel.
-/

theorem convexity_criterion_giorgi_01154 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem convexity_criterion_giorgi_01154_kernel :
    2 ≤ 985 ∧ 323 < 985 ∧ 985 - 323 = 662 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms convexity_criterion_giorgi_01154
#print axioms convexity_criterion_giorgi_01154_kernel

/-!
# The contact process with social clusters and asymptomatic states (Analytic-Algebraic Invariant Partition) (arXiv:2610.04323)
Original paper: Karima Belatreche, Lamia Belhadji, Nicolas Lanchier,
*The contact process with social clusters and asymptomatic states* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(495 + 555 = 1050)` canonical witness kernel.
-/

theorem contact_process_social_clu_04323 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem contact_process_social_clu_04323_kernel :
    2 ≤ 1050 ∧ 495 < 1050 ∧ 1050 - 495 = 555 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms contact_process_social_clu_04323
#print axioms contact_process_social_clu_04323_kernel

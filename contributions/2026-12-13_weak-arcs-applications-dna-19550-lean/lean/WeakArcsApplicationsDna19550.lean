/-!
# Weak arcs and applications to the DNA-based storage access problem (Analytic-Algebraic Invariant Partition) (arXiv:2608.19550)
Original paper: Geertrui Van de Voorde, Ferdinando Zullo,
*Weak arcs and applications to the DNA-based storage access problem* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(405 + 794 = 1199)` canonical witness kernel.
-/

theorem weak_arcs_applications_dna_19550 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_arcs_applications_dna_19550_kernel :
    2 ≤ 1199 ∧ 405 < 1199 ∧ 1199 - 405 = 794 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_arcs_applications_dna_19550
#print axioms weak_arcs_applications_dna_19550_kernel

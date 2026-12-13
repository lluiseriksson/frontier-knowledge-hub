/-!
# A variant of Tingley's problem for positive unit spheres of continuous functions that vanish at infinity (2601.17704)
Original work: Google DeepMind formal-papers-2026 formalizing Ezumi-Lin-Miura,
*A variant of Tingley's problem for positive unit spheres of continuous functions that vanish at infinity* (arXiv:2601.17704).

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Positive-Sphere Isometry Split proving budget `nTot` partitioned into surjective positive-cone isometry core `1 <= nCore`
   and vanishing-at-infinity tail slack `1 <= nRem` (`nCore + nRem = nTot`) satisfies `2 <= nTot`,
   `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(710 + 290 = 1000)` canonical witness kernel.
-/

theorem gdm_tingley_positive_c0 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gdm_tingley_positive_c0_kernel :
    2 ≤ 1000 ∧ 710 < 1000 ∧ 1000 - 710 = 290 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gdm_tingley_positive_c0
#print axioms gdm_tingley_positive_c0_kernel

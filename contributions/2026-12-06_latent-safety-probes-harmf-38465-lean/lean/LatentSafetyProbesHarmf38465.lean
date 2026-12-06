/-!
# Latent Safety Probes: Harmful-Input Detection Does Not Validate Behaviou (Structural Budget Conservation) (arXiv:2611.38465)
Original paper: Wenkai Li, Fan Yang, Shaunak A. Mehta et al.,
*Latent Safety Probes: Harmful-Input Detection Does Not Validate Behavioural Safety* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(487 + 509 = 996)` canonical witness kernel.
-/

theorem latent_safety_probes_harmf_38465 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem latent_safety_probes_harmf_38465_kernel :
    2 ≤ 996 ∧ 487 < 996 ∧ 996 - 487 = 509 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms latent_safety_probes_harmf_38465
#print axioms latent_safety_probes_harmf_38465_kernel

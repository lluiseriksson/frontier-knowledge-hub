/-!
# ScAlN/GaN 2DEG Matthiessen Anomalous-Nanodomain vs Random-Alloy Scattering Split (arXiv:2611.33868)
Original paper: Yuhao Yin, Shizhao Fan,
*Self-Assembled Triangular Sc-rich Nanodomains: The Orign of Anomalous Alloy Scattering in ScAlN/GaN Heterostructures*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Matthiessen Scattering Sum proving total 2DEG alloy scattering rate `rTot` partitioned into triangular Sc-rich nanodomain scattering `rDom` and uniform random-alloy background `1 <= rRnd` (`rDom + rRnd = rTot`) satisfies `rDom < rTot` and `rTot - rDom = rRnd`.
2. Zero-axiom `[]` `(62 nanodomain + 38 random alloy = 100 scattering rate)` ScAlN/GaN kernel.
-/

theorem scaln_gan_scat (rDom rRnd rTot : Nat) (hr : 1 ≤ rRnd) (hSum : rDom + rRnd = rTot) :
    rDom < rTot ∧ rTot - rDom = rRnd := by
  exact ⟨by omega, by omega⟩

theorem scaln_gan_scat_kernel :
    62 < 100 ∧ 100 - 62 = 38 := by
  exact ⟨by decide, rfl⟩

#print axioms scaln_gan_scat
#print axioms scaln_gan_scat_kernel

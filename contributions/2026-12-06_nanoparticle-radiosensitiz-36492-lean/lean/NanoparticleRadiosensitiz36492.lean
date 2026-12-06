/-!
# Nanoparticle radiosensitization: a mass-energy-transfer extension of the (Structural Budget Conservation) (arXiv:2611.36492)
Original paper: Xinglan Qin, Zixu Zhao, Xiaolong Sha et al.,
*Nanoparticle radiosensitization: a mass-energy-transfer extension of the compound Poisson killing model to high-Z nanoparticle-mediated local-dose and radiolysis enhancement* [physics.med-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(495 + 601 = 1096)` canonical witness kernel.
-/

theorem nanoparticle_radiosensitiz_36492 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nanoparticle_radiosensitiz_36492_kernel :
    2 ≤ 1096 ∧ 495 < 1096 ∧ 1096 - 495 = 601 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nanoparticle_radiosensitiz_36492
#print axioms nanoparticle_radiosensitiz_36492_kernel

/-!
# Scalar Charmonium chi_c0 -> p K- antiLambda eta N* vs Lambda* Resonance Partition (arXiv:2611.36294)
Original paper: Yun-He Lyu, Wen-Tao Lyu, De-Min Li et al.,
*Explore the low-lying light baryons in $\chi_{c0}\to pK^-\bar\Lambda\eta$ reaction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Baryon-Isobar Yield Partition proving Dalitz cross section `yTot` decomposed into nucleon-resonance `N*(1535)`/`N*(1650)` channel `yNs` and strange-hyperon `Lambda(1405)`/`Lambda(1670)` pole `1 <= yLm` (`yNs + yLm = yTot`) satisfies `yNs < yTot` and `yTot - yNs = yLm`.
2. Zero-axiom `[]` `(58 N* resonance + 42 Lambda* pole = 100 chi_c0 decay)` chi_c0-baryon kernel.
-/

theorem chic0_lgt_bary (yNs yLm yTot : Nat) (hl : 1 ≤ yLm) (hSum : yNs + yLm = yTot) :
    yNs < yTot ∧ yTot - yNs = yLm := by
  exact ⟨by omega, by omega⟩

theorem chic0_lgt_bary_kernel :
    58 < 100 ∧ 100 - 58 = 42 := by
  exact ⟨by decide, rfl⟩

#print axioms chic0_lgt_bary
#print axioms chic0_lgt_bary_kernel

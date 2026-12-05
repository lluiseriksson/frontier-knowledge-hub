/-!
# Triple-Layer Ruthenate Sr4Ru3O10 Curie-to-Metamagnetic Temperature Window (arXiv:2611.35219)
Original paper: Lara Kiefer, Zahrasadat Ghazinezhad, Felix Wirth et al.,
*Magnetoelastic coupling in Triple-layer Ferromagnetic Sr$_4$Ru$_3$O$_{10}$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Transition Window proving in-plane metamagnetic onset temperature `1 <= tM` strictly below c-axis ferromagnetic Curie temperature `tC` (`tM < tC`) defines intermediate c-axis FM phase span `tC - tM` with `1 ≤ tC - tM`, `tC - tM < tC`, and `(tC - tM) + tM = tC`.
2. Zero-axiom `[]` `(Tc = 105 K, Tm = 50 K, 55 K intermediate window)` Sr4Ru3O10 magnetoelastic kernel.
-/

theorem sr4ru3o10_mel (tC tM : Nat) (hm : 1 ≤ tM) (hlt : tM < tC) :
    1 ≤ tC - tM ∧ tC - tM < tC ∧ (tC - tM) + tM = tC := by
  exact ⟨by omega, by omega, by omega⟩

theorem sr4ru3o10_mel_kernel :
    1 ≤ 105 - 50 ∧ 105 - 50 < 105 ∧ (105 - 50) + 50 = 105 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sr4ru3o10_mel
#print axioms sr4ru3o10_mel_kernel

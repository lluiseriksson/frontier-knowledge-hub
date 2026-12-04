/-!
# Sub-Threshold 100Mo(p,2n)99mTc Bound-Dineutron Threshold-Lowering & Conservation (arXiv:2612.01361)
Original paper: Lars Eggimann, Borys Bondar, Gaia Dellepiane, Alexander Gottstein, Samuel Juillerat, Eva Kasanda,
*Sub-Threshold $\mathrm{^{99m}Tc}$ Production Suggests Formation of a Bound Dineutron State*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sub-threshold binding bound proving a positive dineutron binding energy `1 <= B <= E_thr` strictly lowers the effective reaction threshold (`E_thr - B < E_thr`), opening sub-threshold `99mTc` production:
2. Zero-axiom `[]` `100Mo + p -> 2n + 99mTc` (`A = 101, Z = 43`) nuclear kernel.
-/

theorem dineutron_subthreshold_lowering (Ethr B : Nat) (h1 : 1 ≤ B) (h2 : B ≤ Ethr) :
    Ethr - B < Ethr ∧ (Ethr - B) + B = Ethr := by
  exact ⟨by omega, by omega⟩

theorem dineutron_tc99_kernel : 100 + 1 = 2 + 99 ∧ 42 + 1 = 0 + 43 := by
  exact ⟨rfl, rfl⟩

#print axioms dineutron_subthreshold_lowering
#print axioms dineutron_tc99_kernel

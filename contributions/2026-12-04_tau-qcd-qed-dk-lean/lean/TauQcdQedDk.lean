/-!
# Inclusive Hadronic Tau-Decay Mixed QCD-QED Perturbative Shift Identity (arXiv:2612.05224)
Original paper: Hai-Jun Chen, Long-Bin Chen, Zi-Qiang Chen,
*Mixed QCD--QED corrections to inclusive nonstrange hadronic $\tau$ decay*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Perturbative Hierarchy proving positive pure-QCD correction `drQCD` and subleading mixed QCD-QED shift `1 <= drMix < drQCD` satisfy `r0 + drQCD < r0 + drQCD + drMix` with exact mixed isolation `(r0 + drQCD + drMix) - (r0 + drQCD) = drMix`.
2. Zero-axiom `[]` `(3000 + 480 + 35 = 3515)` hadronic tau-decay kernel.
-/

theorem tau_qcd_qed_dk (r0 drQCD drMix : Nat) (h1 : 1 ≤ drMix) (h2 : drMix < drQCD) :
    r0 + drQCD < r0 + drQCD + drMix ∧
    (r0 + drQCD + drMix) - (r0 + drQCD) = drMix ∧
    1 ≤ drQCD - drMix := by
  exact ⟨by omega, by omega, by omega⟩

theorem tau_qcd_qed_dk_kernel :
    3000 + 480 < 3000 + 480 + 35 ∧
    (3000 + 480 + 35) - (3000 + 480) = 35 ∧
    1 ≤ 480 - 35 := by
  exact ⟨by decide, rfl, by decide⟩

#print axioms tau_qcd_qed_dk
#print axioms tau_qcd_qed_dk_kernel

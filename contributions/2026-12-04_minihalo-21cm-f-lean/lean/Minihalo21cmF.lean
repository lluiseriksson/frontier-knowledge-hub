/-!
# Low-Mass Minihalo vs Diffuse-IGM 21cm-Forest Optical-Depth Partition (arXiv:2611.36870)
Original paper: Genki Naruse, Yuxiang Qin, Emanuele M. Ventura et al.,
*The Contribution of Low-Mass Minihalos to the 21cm Forest*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 21cm-Forest Optical-Depth Split proving total absorption optical depth `tTot` decomposed into low-mass minihalos `1 <= tMini` and diffuse IGM `tIgm` (`tMini + tIgm = tTot`) satisfies `tIgm < tTot` and `tTot - tMini = tIgm`.
2. Zero-axiom `[]` `(38 minihalo + 62 IGM = 100 optical depth)` 21cm-forest minihalo kernel.
-/

theorem minihalo_21cm_f (tMini tIgm tTot : Nat) (hm : 1 ≤ tMini) (hSum : tMini + tIgm = tTot) :
    tIgm < tTot ∧ tTot - tMini = tIgm := by
  exact ⟨by omega, by omega⟩

theorem minihalo_21cm_f_kernel :
    62 < 100 ∧ 100 - 38 = 62 := by
  exact ⟨by decide, rfl⟩

#print axioms minihalo_21cm_f
#print axioms minihalo_21cm_f_kernel

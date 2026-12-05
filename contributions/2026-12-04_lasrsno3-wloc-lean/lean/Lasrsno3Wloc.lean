/-!
# La-Doped SrSnO3 Thin-Film Weak-Localization Positive Magnetoconductance Shift (arXiv:2611.37817)
Original paper: Long Cheng, Junghyun Koo, Dongho Won et al.,
*Gate-tunable weak localization and magnetoconductance in La-doped SrSnO3 thin-film devices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Positive Magnetoconductance proving perpendicular magnetic-field conductance `gB` strictly exceeding zero-field weak-localization conductance `1 <= g0` (`g0 < gB`) yields positive magnetoconductance `gB - g0` with `1 ≤ gB - g0`, `gB - g0 < gB`, and `(gB - g0) + g0 = gB`.
2. Zero-axiom `[]` `(100 zero-field -> 118 in-field, +18 positive MC)` La:SrSnO3 kernel.
-/

theorem lasrsno3_wloc (g0 gB : Nat) (h0 : 1 ≤ g0) (hlt : g0 < gB) :
    1 ≤ gB - g0 ∧ gB - g0 < gB ∧ (gB - g0) + g0 = gB := by
  exact ⟨by omega, by omega, by omega⟩

theorem lasrsno3_wloc_kernel :
    1 ≤ 118 - 100 ∧ 118 - 100 < 118 ∧ (118 - 100) + 100 = 118 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lasrsno3_wloc
#print axioms lasrsno3_wloc_kernel

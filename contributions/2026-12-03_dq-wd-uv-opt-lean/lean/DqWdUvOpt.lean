/-!
# Cool DQ White Dwarfs: UV–Optical Carbon-Abundance Discrepancy Telescoping (arXiv:2612.02802)
Original paper: Detlev Koester, Mairi W. O'Brien, Pier-Emmanuel Tremblay, and Boris T. Gänsicke,
*A possible explanation for the ultraviolet-optical abundance discrepancy in cool DQ white dwarfs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spectroscopic abundance-discrepancy telescoping theorem:
   for UV-inferred `Auv`, optical Swan-band `Aopt`, and true atmospheric abundance `Atrue : Int`,
   proves `(Auv - Atrue) - (Aopt - Atrue) = Auv - Aopt` AND exact consistency equivalence
   `Auv - Aopt = 0 ↔ Auv = Aopt`!
2. Zero-axiom `[]` `(Auv = -52, Aopt = -60 -> UV-optical offset +8 = +0.8 dex independent of Atrue)` kernel.
-/

theorem dq_white_dwarf_uv_optical_discrepancy_universal (Auv Aopt Atrue : Int) :
    (Auv - Atrue) - (Aopt - Atrue) = Auv - Aopt ∧
    (Auv - Aopt = 0 ↔ Auv = Aopt) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem dq_wd_uv_opt_kernel :
    ((((-52) - (-55)) - ((-60) - (-55)) : Int) = (-52) - (-60)) ∧ (((-52) - (-60) : Int) = 8) :=
  ⟨rfl, rfl⟩

#print axioms dq_white_dwarf_uv_optical_discrepancy_universal
#print axioms dq_wd_uv_opt_kernel

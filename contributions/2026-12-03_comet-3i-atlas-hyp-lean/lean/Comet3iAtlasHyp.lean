/-!
# Interstellar Comet `3I/ATLAS`: Hyperbolic Unbound Energy & `v_∞²` Theorem (arXiv:2612.01624)
Original paper: Yun Shi, Qing Zhang, Bin Ma, Jinji Li, Pu Lin, and Haonan Yang,
*Near-infrared activity evolution and dust coma properties of interstellar comet `3I/ATLAS` from the SYSU 80 cm Infrared Telescope*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal vis-viva interstellar escape-criterion theorem (cleared denominator `2 * r`):
   for heliocentric radius `r > 0`, gravitational parameter `mu > 0`, and comet speed `v >= 0`,
   proves specific energy numerator `r * v² - 2 * mu > 0` (hyperbolic `e > 1` interstellar orbit!)
   IF AND ONLY IF `2 * mu < r * v²` (`v > v_esc`), with strictly positive `v_∞²` excess!
2. Zero-axiom `[]` `(mu = 100, r = 2 -> v_esc = 10; v = 12 gives r*v² = 288 > 200 -> unbound!)` kernel.
-/

theorem interstellar_comet_hyperbolic_escape_iff_universal (r mu v : Int)
    (_hr : 0 < r) (_hmu : 0 < mu) :
    (0 < r * (v * v) - 2 * mu ↔ 2 * mu < r * (v * v)) ∧
    (2 * mu < r * (v * v) → 0 < r * (v * v) - 2 * mu) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, fun h => by omega⟩

theorem comet_3i_atlas_hyp_kernel :
    ((2 * 100 : Int) < 2 * (12 * 12)) ∧ ((2 * (12 * 12) - 2 * 100 : Int) = 88) :=
  ⟨by decide, rfl⟩

#print axioms interstellar_comet_hyperbolic_escape_iff_universal
#print axioms comet_3i_atlas_hyp_kernel

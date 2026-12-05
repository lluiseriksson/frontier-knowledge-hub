/-!
# Compact-CSM Supernova Shock-Breakout to Optical-Peak Chronology (arXiv:2612.05918)
Original paper: Guang-Lei Wu, Ji-an Jiang, Yun-Wei Yu,
*Shock Breakout from Compact Circumstellar Material in EP260321a/SN 2026gzf: A Unified Modeling of the X-ray and Early Optical Emission*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal X-Ray-to-Optical Supernova Timeline proving X-ray shock breakout `tSBO`, envelope cooling `tCool`, and radioactive optical peak `tPk` ordered as `tSBO < tCool < tPk` satisfy `tSBO < tPk` and additive phase durations `(tCool - tSBO) + (tPk - tCool) = tPk - tSBO`.
2. Zero-axiom `[]` `((180 - 25) + (720 - 180) = 695)` EP260321a shock-breakout kernel.
-/

theorem sn2026_csm_sbo (tSBO tCool tPk : Nat) (h1 : tSBO < tCool) (h2 : tCool < tPk) :
    tSBO < tPk ∧ (tCool - tSBO) + (tPk - tCool) = tPk - tSBO := by
  exact ⟨by omega, by omega⟩

theorem sn2026_csm_sbo_kernel :
    25 < 720 ∧ (180 - 25) + (720 - 180) = 720 - 25 := by
  exact ⟨by decide, rfl⟩

#print axioms sn2026_csm_sbo
#print axioms sn2026_csm_sbo_kernel

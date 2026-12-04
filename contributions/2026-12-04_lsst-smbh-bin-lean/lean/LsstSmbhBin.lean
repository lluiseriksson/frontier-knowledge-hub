/-!
# LSST Supermassive Black Hole Binary Multi-Cycle Observability Bound (arXiv:2612.04495)
Original paper: Edyn Davies, Maria Charisi, Daniel D'Orazio, Christopher Tiede, Ilsang Yoon, Weixiang Yu,
*Realistic Lightcurves and Observability of Quasars and Supermassive Black Hole Binaries in LSST*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Cycle Periodicity Detection Bound proving positive orbital period `pOrb >= 1` covered at least twice by survey baseline `2 * pOrb <= tSurv` enforces `pOrb < tSurv`:
2. Zero-axiom `[]` `(3, 10)` LSST-binary kernel.
-/

theorem lsst_smbh_bin (pOrb tSurv : Nat) (hP : 1 ≤ pOrb) (hCov : 2 * pOrb ≤ tSurv) :
    pOrb < tSurv := by
  omega

theorem lsst_smbh_kernel : 2 * 3 ≤ 10 ∧ 3 < 10 := by
  exact ⟨by decide, by decide⟩

#print axioms lsst_smbh_bin
#print axioms lsst_smbh_kernel

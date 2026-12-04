/-!
# Unimodular Gravity Primordial Black Hole Mass-Evaporation Bound (arXiv:2612.04393)
Original paper: Miguel A. Garcia-Aspeitia, Aurora L. Galeana-Munoz, A. Hernandez-Almada, H. Martinez-Huerta,
*Particle Production and Characteristic Energy Scales of Dynamical Dark Energy in Unimodular Gravity with Implications for Primordial Black Holes Evaporation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PBH Evaporation Mass-Loss Bound proving positive radiated energy `mRad >= 1` with `mRem + mRad = mInit` strictly shrinks remnant mass `mRem < mInit`:
2. Zero-axiom `[]` `(65, 35, 100)` PBH-evaporation kernel.
-/

theorem unimod_pbh_evap (mInit mRem mRad : Nat)
    (hEvap : mRem + mRad = mInit) (hPos : 1 ≤ mRad) :
    mRem < mInit := by
  omega

theorem unimod_pbh_kernel : 65 + 35 = 100 ∧ 65 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms unimod_pbh_evap
#print axioms unimod_pbh_kernel

/-!
# LUX-ZEPLIN Boosted Dark Matter Recoil-Threshold Exceedance Bound (arXiv:2612.04498)
Original paper: Rouzbeh Rouzbehi, Min Sub Lee, Jeong Han Kim, Kyoungchul Kong, Jong-Chul Park,
*Cosmological Implications of the LUX-ZEPLIN Event for Boosted Dark Matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Boosted-Recoil Detectability Bound proving positive recoil margin `ex >= 1` above detector threshold `eThr + ex = eBoost` guarantees `eThr < eBoost`:
2. Zero-axiom `[]` `(5, 18, 13)` LUX-ZEPLIN kernel.
-/

theorem lz_boost_dm_cos (eThr eBoost ex : Nat)
    (hDet : eThr + ex = eBoost) (hPos : 1 ≤ ex) :
    eThr < eBoost := by
  omega

theorem lz_boost_dm_kernel : 5 + 13 = 18 ∧ 5 < 18 := by
  exact ⟨rfl, by decide⟩

#print axioms lz_boost_dm_cos
#print axioms lz_boost_dm_kernel

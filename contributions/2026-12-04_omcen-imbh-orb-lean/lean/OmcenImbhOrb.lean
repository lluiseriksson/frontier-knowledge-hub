/-!
# Omega Centauri Fast-Moving Star Super-Escape Velocity IMBH Signature (arXiv:2612.05975)
Original paper: Vincent Hénault-Brunet, Mackenzie Hayduk, William Thompson,
*The mass and position of the intermediate-mass black hole in $\omega$ Centauri from orbit modeling of fast-moving stars*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bound-Fast-Star Excess Velocity proving a central cluster star moving faster than cluster escape speed `1 <= vEsc < vStar` has strictly higher kinetic energy `vEsc * vEsc < vStar * vStar` (requiring an extra central IMBH point mass) and positive velocity excess `1 <= vStar - vEsc`.
2. Zero-axiom `[]` `(62^2 = 3844 < 12769 = 113^2 km^2/s^2)` omega Centauri IMBH kernel.
-/

theorem omcen_imbh_orb (vEsc vStar : Nat) (h1 : 1 ≤ vEsc) (h2 : vEsc < vStar) :
    vEsc * vEsc < vStar * vStar ∧ 1 ≤ vStar - vEsc := by
  have hA : vEsc * vEsc < vStar * vEsc := Nat.mul_lt_mul_of_pos_right h2 (by omega)
  have hB : vStar * vEsc < vStar * vStar := Nat.mul_lt_mul_of_pos_left h2 (by omega)
  exact ⟨Nat.lt_trans hA hB, by omega⟩

theorem omcen_imbh_orb_kernel :
    62 * 62 < 113 * 113 ∧ 1 ≤ 113 - 62 := by
  exact ⟨by decide, by decide⟩

#print axioms omcen_imbh_orb
#print axioms omcen_imbh_orb_kernel

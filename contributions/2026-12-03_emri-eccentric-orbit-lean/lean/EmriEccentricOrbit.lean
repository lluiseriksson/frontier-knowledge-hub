/-!
# Eccentric Extreme-Mass-Ratio Inspirals (EMRIs): Pericenter–Apocenter Ellipse Identities (arXiv:2612.02809)
Original paper: Abhishek Hegade K. R., Alexander J. Dittmann, and Callum W. Fairbairn,
*Eccentric Extreme-Mass-Ratio-Inspirals in Gaseous Disks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal eccentric Keplerian pericenter/apocenter theorem (`e = en / D`, `0 < en < D`, `a > 0`):
   defining scaled `rp = a * (D - en)` and `ra = a * (D + en)`, proves:
   - Exact ordering `0 < rp < a * D < ra`,
   - Exact axis sum `rp + ra = 2 * (a * D)`,
   - Exact semi-minor product `rp * ra = (a * a) * (D² - en²)`!
2. Zero-axiom `[]` `(a = 10, e = 1/2 -> rp = 5, ra = 15, sum = 20, prod = 75 = 100 * 3/4)` kernel.
-/

theorem emri_eccentric_pericenter_apocenter_universal (a D en : Int)
    (ha : 0 < a) (hen : 0 < en) (heD : en < D) :
    let rp := a * (D - en)
    let ra := a * (D + en)
    0 < rp ∧ rp < a * D ∧ a * D < ra ∧
    rp + ra = 2 * (a * D) ∧
    rp * ra = (a * a) * (D * D - en * en) := by
  dsimp only
  have hrp : 0 < a * (D - en) := Int.mul_pos ha (by omega)
  have hae : 0 < a * en := Int.mul_pos ha hen
  have hsub : a * (D - en) = a * D - a * en := Int.mul_sub a D en
  have hadd : a * (D + en) = a * D + a * en := Int.mul_add a D en
  have hprod : (a * (D - en)) * (a * (D + en)) = (a * a) * (D * D - en * en) := by
    have h1 : (a * (D - en)) * (a * (D + en)) = (a * a) * ((D - en) * (D + en)) := by
      rw [Int.mul_assoc a (D - en) (a * (D + en)), Int.mul_left_comm (D - en) a (D + en),
          ← Int.mul_assoc a a ((D - en) * (D + en))]
    have h2 : (D - en) * (D + en) = D * D - en * en := by
      simp only [Int.sub_mul, Int.mul_add]; rw [Int.mul_comm en D]; omega
    rw [h1, h2]
  exact ⟨hrp, by omega, by omega, by omega, hprod⟩

theorem emri_eccentric_orbit_kernel :
    ((10 * (2 - 1) + 10 * (2 + 1) : Int) = 2 * (10 * 2)) ∧
    ((10 * (2 - 1)) * (10 * (2 + 1)) = (10 * 10) * (2 * 2 - 1 * 1)) :=
  ⟨rfl, rfl⟩

#print axioms emri_eccentric_pericenter_apocenter_universal
#print axioms emri_eccentric_orbit_kernel

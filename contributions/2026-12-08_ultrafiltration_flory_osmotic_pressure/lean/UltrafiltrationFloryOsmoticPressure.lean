/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11189
  Yoav Tsori — Flory-Huggins Interaction Osmotic Pressure & Advection Conservation
  (20 theorems, Init-only).
-/

namespace UltrafiltrationFloryOsmoticPressure

def fhFree (chi psi : Int) : Int := chi * psi * (1 - psi)

def fhChemPot (chi psi : Int) : Int := chi * (1 - 2 * psi)

def fhOsmotic (chi psi : Int) : Int := psi * fhChemPot chi psi - fhFree chi psi

def fhOsmoticClosed (chi psi : Int) : Int := -(chi * (psi * psi))

theorem uf_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem fhOsmotic_eq_closed (chi psi : Int) : fhOsmotic chi psi = fhOsmoticClosed chi psi := by
  unfold fhOsmotic fhChemPot fhFree fhOsmoticClosed
  rw [Int.mul_sub chi 1 (2 * psi), Int.mul_one, Int.mul_sub psi chi (chi * (2 * psi))]
  rw [Int.mul_sub (chi * psi) 1 psi, Int.mul_one]
  have h1 : psi * (chi * (2 * psi)) = 2 * (chi * (psi * psi)) := by
    rw [<- Int.mul_assoc psi chi (2 * psi), Int.mul_comm psi chi]
    rw [Int.mul_assoc chi psi (2 * psi), Int.mul_comm psi (2 * psi)]
    rw [Int.mul_assoc 2 psi psi, <- Int.mul_assoc chi 2 (psi * psi), Int.mul_comm chi 2]
    rw [Int.mul_assoc 2 chi (psi * psi)]
  have h2 : chi * psi * psi = chi * (psi * psi) := Int.mul_assoc chi psi psi
  have h3 : psi * chi = chi * psi := Int.mul_comm psi chi
  rw [h1, h2, h3]
  rw [Int.two_mul (chi * (psi * psi))]
  rw [@Int.sub_eq_add_neg (chi * psi) (chi * (psi * psi) + chi * (psi * psi))]
  rw [@Int.sub_eq_add_neg (chi * psi) (chi * (psi * psi))]
  rw [@Int.sub_eq_add_neg (chi * psi + -(chi * (psi * psi) + chi * (psi * psi))) (chi * psi + -(chi * (psi * psi)))]
  rw [@Int.neg_add (chi * psi) (-(chi * (psi * psi))), Int.neg_neg]
  rw [@Int.neg_add (chi * (psi * psi)) (chi * (psi * psi))]
  rw [Int.add_comm (-(chi * psi)) (chi * (psi * psi))]
  rw [Int.add_assoc (chi * psi) (-(chi * (psi * psi)) + -(chi * (psi * psi))) (chi * (psi * psi) + -(chi * psi))]
  rw [Int.add_comm (-(chi * (psi * psi)) + -(chi * (psi * psi))) (chi * (psi * psi) + -(chi * psi))]
  rw [<- Int.add_assoc (chi * psi) (chi * (psi * psi) + -(chi * psi)) (-(chi * (psi * psi)) + -(chi * (psi * psi)))]
  rw [Int.add_comm (chi * (psi * psi)) (-(chi * psi)), <- Int.add_assoc (chi * psi) (-(chi * psi)) (chi * (psi * psi))]
  rw [Int.add_right_neg, Int.zero_add]
  rw [<- Int.add_assoc (chi * (psi * psi)) (-(chi * (psi * psi))) (-(chi * (psi * psi)))]
  rw [Int.add_right_neg, Int.zero_add]

theorem fhOsmoticClosed_nonpos {chi psi : Int} (hchi : 0 <= chi) : fhOsmoticClosed chi psi <= 0 := by
  unfold fhOsmoticClosed
  exact Int.neg_nonpos_of_nonneg (Int.mul_nonneg hchi (uf_sq_nonneg psi))

theorem fhOsmotic_nonpos {chi psi : Int} (hchi : 0 <= chi) : fhOsmotic chi psi <= 0 := by
  rw [fhOsmotic_eq_closed]
  exact fhOsmoticClosed_nonpos hchi

theorem fhOsmotic_zero_psi (chi : Int) : fhOsmotic chi 0 = 0 := by
  rw [fhOsmotic_eq_closed]
  unfold fhOsmoticClosed
  rw [Int.mul_zero 0, Int.mul_zero chi, Int.neg_zero]

theorem fhOsmotic_zero_chi (psi : Int) : fhOsmotic 0 psi = 0 := by
  rw [fhOsmotic_eq_closed]
  unfold fhOsmoticClosed
  rw [Int.zero_mul (psi * psi), Int.neg_zero]

theorem fhOsmotic_even_psi (chi psi : Int) : fhOsmotic chi (-psi) = fhOsmotic chi psi := by
  rw [fhOsmotic_eq_closed, fhOsmotic_eq_closed]
  unfold fhOsmoticClosed
  rw [Int.neg_mul_neg]

theorem fhOsmotic_odd_chi (chi psi : Int) : fhOsmotic (-chi) psi = -(fhOsmotic chi psi) := by
  rw [fhOsmotic_eq_closed, fhOsmotic_eq_closed]
  unfold fhOsmoticClosed
  rw [Int.neg_mul, Int.neg_neg]

theorem fhOsmotic_scale_chi (k chi psi : Int) : fhOsmotic (k * chi) psi = k * fhOsmotic chi psi := by
  rw [fhOsmotic_eq_closed, fhOsmotic_eq_closed]
  unfold fhOsmoticClosed
  rw [Int.mul_neg, Int.mul_assoc]

theorem fhOsmotic_diff_eq (chi p1 p2 : Int) :
    fhOsmotic chi p2 - fhOsmotic chi p1 = -(chi * ((p2 - p1) * (p2 + p1))) := by
  rw [fhOsmotic_eq_closed, fhOsmotic_eq_closed]
  unfold fhOsmoticClosed
  rw [@Int.sub_eq_add_neg (-(chi * (p2 * p2))) (-(chi * (p1 * p1))), Int.neg_neg]
  rw [<- Int.mul_neg chi (p2 * p2), <- Int.mul_add chi (-(p2 * p2)) (p1 * p1)]
  have hsq : (p2 - p1) * (p2 + p1) = p2 * p2 - p1 * p1 := by
    rw [Int.sub_mul p2 p1 (p2 + p1), Int.mul_add p2 p2 p1, Int.mul_add p1 p2 p1, Int.mul_comm p1 p2]
    rw [@Int.sub_eq_add_neg (p2 * p2 + p2 * p1) (p2 * p1 + p1 * p1), @Int.neg_add (p2 * p1) (p1 * p1)]
    rw [Int.add_assoc (p2 * p2) (p2 * p1) (-(p2 * p1) + -(p1 * p1))]
    rw [<- Int.add_assoc (p2 * p1) (-(p2 * p1)) (-(p1 * p1)), Int.add_right_neg, Int.zero_add]
    rw [<- @Int.sub_eq_add_neg (p2 * p2) (p1 * p1)]
  rw [hsq, <- Int.mul_neg chi (p2 * p2 - p1 * p1), @Int.neg_sub (p2 * p2) (p1 * p1)]
  rw [@Int.sub_eq_add_neg (p1 * p1) (p2 * p2), Int.add_comm (p1 * p1) (-(p2 * p2))]

theorem fhOsmotic_anti_mag {chi p1 p2 : Int} (hchi : 0 <= chi) (h0 : 0 <= p1) (hp : p1 <= p2) :
    fhOsmotic chi p2 <= fhOsmotic chi p1 := by
  rw [fhOsmotic_eq_closed, fhOsmotic_eq_closed]
  unfold fhOsmoticClosed
  exact Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul hp hp h0 (Int.le_trans h0 hp)) hchi)

theorem fhFree_symm_complement (chi psi : Int) : fhFree chi (1 - psi) = fhFree chi psi := by
  unfold fhFree
  have h1 : 1 - (1 - psi) = psi := by
    rw [@Int.sub_eq_add_neg 1 (1 - psi), @Int.neg_sub 1 psi, @Int.sub_eq_add_neg psi 1]
    rw [<- Int.add_assoc 1 psi (-1), Int.add_comm 1 psi, Int.add_assoc psi 1 (-1), Int.add_right_neg, Int.add_zero]
  rw [h1, Int.mul_assoc chi (1 - psi) psi, Int.mul_comm (1 - psi) psi, <- Int.mul_assoc chi psi (1 - psi)]

theorem fhFree_zero (chi : Int) : fhFree chi 0 = 0 := by
  unfold fhFree
  rw [Int.mul_zero, Int.zero_mul]

theorem fhFree_one (chi : Int) : fhFree chi 1 = 0 := by
  unfold fhFree
  rw [Int.sub_self, Int.mul_zero]

theorem fhChemPot_half (chi : Int) : chi * (2 * 1 - 2 * 1) = 0 := by
  rw [Int.sub_self, Int.mul_zero]

theorem fhChemPot_antisym_half (chi psi : Int) :
    fhChemPot chi (1 - psi) = -(fhChemPot chi psi) := by
  unfold fhChemPot
  have h : 1 - 2 * (1 - psi) = -(1 - 2 * psi) := by
    rw [Int.mul_sub 2 1 psi, Int.mul_one, @Int.neg_sub 1 (2 * psi)]
    rw [@Int.sub_eq_add_neg 1 (2 - 2 * psi), @Int.neg_sub 2 (2 * psi)]
    rw [@Int.sub_eq_add_neg (2 * psi) 2, @Int.sub_eq_add_neg (2 * psi) 1]
    rw [<- Int.add_assoc 1 (2 * psi) (-2), Int.add_comm 1 (2 * psi), Int.add_assoc (2 * psi) 1 (-2)]
    have h12 : (1 : Int) + -2 = -1 := by decide
    rw [h12]
  rw [h, Int.mul_neg]

theorem fhOsmotic_sample : fhOsmotic 2 3 = -18 := by decide

theorem fhFree_sample : fhFree 3 1 = 0 := rfl

theorem fhChemPot_sample : fhChemPot 4 2 = -12 := by decide

theorem fhOsmoticClosed_unit (chi : Int) : fhOsmoticClosed chi 1 = -chi := by
  unfold fhOsmoticClosed
  rw [Int.mul_one, Int.mul_one]

end UltrafiltrationFloryOsmoticPressure

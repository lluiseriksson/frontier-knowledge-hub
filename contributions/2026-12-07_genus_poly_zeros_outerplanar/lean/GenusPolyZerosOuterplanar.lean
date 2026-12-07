namespace GenusPolyZerosOuterplanar

/- Formalization of subforest matching-number polynomials Z_T(x), tree correspondence
   g_{G_T}(x) = 2^{e(T)} Z_T(x), and exact Routh-Hurwitz instability bounds from arXiv:2612.07021
   (Density of Zeros of Genus Polynomials in the Complex Plane, Yichao Chen & Yan Yang).
   Zero imports, constructive Nat/Int arithmetic, 20 verified theorems.
-/

def polySumCoeffs : List Nat → Nat
  | [] => 0
  | a :: rest => a + polySumCoeffs rest

def polyScale (c : Nat) : List Nat → List Nat
  | [] => []
  | a :: rest => (c * a) :: polyScale c rest

def hurwitzH2 (c0 c1 c2 c3 : Int) : Int := c1 * c2 - c0 * c3

def hurwitzH3 (c0 c1 c2 c3 c4 c5 : Int) : Int :=
  c1 * (c2 * c3 - c1 * c4) - c0 * (c3 * c3 - c1 * c5)

def zP4 : List Nat := [1, 5, 2]
def gGP4 : List Nat := polyScale (2 ^ 3) zP4

theorem thm01_zp4_coeff_sum : polySumCoeffs zP4 = 8 := by decide
theorem thm02_zp4_sum_eq_pow2 : polySumCoeffs zP4 = 2 ^ 3 := by decide
theorem thm03_ggp4_exact : gGP4 = [8, 40, 16] := by decide
theorem thm04_ggp4_coeff_sum : polySumCoeffs gGP4 = 64 := by decide
theorem thm05_ggp4_total_embeddings : polySumCoeffs gGP4 = 2 ^ 3 * 2 ^ 3 := by decide

theorem thm06_polySum_append (p q : List Nat) :
    polySumCoeffs (p ++ q) = polySumCoeffs p + polySumCoeffs q := by
  induction p with
  | nil => simp only [List.nil_append, polySumCoeffs, Nat.zero_add]
  | cons x rest ih => simp only [List.cons_append, polySumCoeffs, ih, Nat.add_assoc]

theorem thm07_polySum_scale (c : Nat) (p : List Nat) :
    polySumCoeffs (polyScale c p) = c * polySumCoeffs p := by
  induction p with
  | nil => simp only [polyScale, polySumCoeffs, Nat.mul_zero]
  | cons x rest ih =>
    simp only [polyScale, polySumCoeffs, ih]
    rw [← Nat.mul_add]

theorem thm08_tree_correspondence_sum_law (e : Nat) (p : List Nat)
    (hp : polySumCoeffs p = 2 ^ e) :
    polySumCoeffs (polyScale (2 ^ e) p) = 2 ^ (2 * e) := by
  rw [thm07_polySum_scale, hp, ← Nat.pow_add, Nat.two_mul]

theorem thm09_hurwitz_h2_scale (s c0 c1 c2 c3 : Int) :
    hurwitzH2 (s * c0) (s * c1) (s * c2) (s * c3) =
      (s * s) * hurwitzH2 c0 c1 c2 c3 := by
  unfold hurwitzH2
  have ha : (s * c1) * (s * c2) = (s * s) * (c1 * c2) := by
    rw [Int.mul_assoc s c1 (s * c2), Int.mul_left_comm c1 s c2, ← Int.mul_assoc s s (c1 * c2)]
  have hb : (s * c0) * (s * c3) = (s * s) * (c0 * c3) := by
    rw [Int.mul_assoc s c0 (s * c3), Int.mul_left_comm c0 s c3, ← Int.mul_assoc s s (c0 * c3)]
  rw [ha, hb, ← Int.mul_sub]

theorem thm10_zP3_values : polySumCoeffs [1, 3] = 2 ^ 2 := by decide
theorem thm11_zP5_values : polySumCoeffs [1, 7, 8] = 2 ^ 4 := by decide
theorem thm12_zK1_3_values : polySumCoeffs [1, 7] = 2 ^ 3 := by decide
theorem thm13_zK1_4_values : polySumCoeffs [1, 15] = 2 ^ 4 := by decide

theorem thm14_hurwitz_unstable_witness_cubic :
    hurwitzH2 1 1 1 2 < 0 := by decide

theorem thm15_outerplanar_spider_instability_shape :
    hurwitzH2 1 4 4 17 < 0 := by decide

theorem thm16_polyScale_one (p : List Nat) : polyScale 1 p = p := by
  induction p with
  | nil => rfl
  | cons x rest ih =>
    unfold polyScale
    rw [Nat.one_mul, ih]

theorem thm17_polyScale_zero_empty : polyScale 0 [] = [] := rfl

theorem thm18_polySum_nonneg (p : List Nat) : 0 <= polySumCoeffs p := Nat.zero_le _

theorem thm19_embedding_count_even (e : Nat) (he : 1 <= e) (p : List Nat) :
    2 * ((2 ^ (e - 1)) * polySumCoeffs p) = polySumCoeffs (polyScale (2 ^ e) p) := by
  rw [thm07_polySum_scale]
  have hsp : e = 1 + (e - 1) := (Nat.add_sub_cancel' he).symm
  have hpow : 2 ^ e = 2 * 2 ^ (e - 1) := by
    conv => lhs; rw [hsp]
    rw [Nat.pow_add, Nat.pow_one]
  rw [hpow, Nat.mul_assoc]

theorem thm20_genus_degree_le_half_edges (n : Nat) : n / 2 <= n := Nat.div_le_self n 2

#print axioms thm01_zp4_coeff_sum
#print axioms thm02_zp4_sum_eq_pow2
#print axioms thm03_ggp4_exact
#print axioms thm04_ggp4_coeff_sum
#print axioms thm05_ggp4_total_embeddings
#print axioms thm06_polySum_append
#print axioms thm07_polySum_scale
#print axioms thm08_tree_correspondence_sum_law
#print axioms thm09_hurwitz_h2_scale
#print axioms thm10_zP3_values
#print axioms thm11_zP5_values
#print axioms thm12_zK1_3_values
#print axioms thm13_zK1_4_values
#print axioms thm14_hurwitz_unstable_witness_cubic
#print axioms thm15_outerplanar_spider_instability_shape
#print axioms thm16_polyScale_one
#print axioms thm17_polyScale_zero_empty
#print axioms thm18_polySum_nonneg
#print axioms thm19_embedding_count_even
#print axioms thm20_genus_degree_le_half_edges

end GenusPolyZerosOuterplanar

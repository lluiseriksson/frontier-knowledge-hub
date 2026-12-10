-- HadronBFNetworkHolonomy.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09993

namespace HadronBFNetworkHolonomy

def edgeNet (s t : Int) : Int := s - t

def stripBoundary (b1 a1 b0 a0 : Int) : Int := b1 * a1 - b0 * a0

def vertexDiv3 (s1 j1 s2 j2 s3 j3 : Int) : Int := s1 * j1 + s2 * j2 + s3 * j3

def triBaryonCharge (q1 q2 q3 : Int) : Int := q1 + q2 + q3

def bfDensity (b f : Int) : Int := b * f

theorem edgeNet_antisymm (s t : Int) : edgeNet t s = -edgeNet s t := by
  dsimp [edgeNet]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem edgeNet_self (s : Int) : edgeNet s s = 0 :=
  Int.sub_self s

theorem edgeNet_shift_invariant (s t c : Int) :
    edgeNet (s + c) (t + c) = edgeNet s t := by
  dsimp [edgeNet]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : s + c + (-t + -c) = (s + -t) + (c + -c) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem edgeNet_telescope3 (v0 v1 v2 v3 : Int) :
    edgeNet v1 v0 + edgeNet v2 v1 + edgeNet v3 v2 = edgeNet v3 v0 := by
  dsimp [edgeNet]
  simp only [Int.sub_eq_add_neg]
  have ha : v1 + -v0 + (v2 + -v1) + (v3 + -v2) =
      (v1 + -v1) + (v2 + -v2) + (v3 + -v0) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem edgeNet_closed_loop3 (v0 v1 v2 : Int) :
    edgeNet v1 v0 + edgeNet v2 v1 + edgeNet v0 v2 = 0 := by
  rw [edgeNet_telescope3 v0 v1 v2 v0, edgeNet_self v0]

theorem stripBoundary_telescope (b0 a0 b1 a1 b2 a2 : Int) :
    stripBoundary b1 a1 b0 a0 + stripBoundary b2 a2 b1 a1 = stripBoundary b2 a2 b0 a0 := by
  dsimp [stripBoundary]
  simp only [Int.sub_eq_add_neg]
  have ha : b1 * a1 + -(b0 * a0) + (b2 * a2 + -(b1 * a1)) =
      (b1 * a1 + -(b1 * a1)) + (b2 * a2 + -(b0 * a0)) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem stripBoundary_closed_loop (b0 a0 b1 a1 b2 a2 : Int) :
    stripBoundary b1 a1 b0 a0 + stripBoundary b2 a2 b1 a1 + stripBoundary b0 a0 b2 a2 = 0 := by
  rw [stripBoundary_telescope]
  dsimp [stripBoundary]
  simp only [Int.sub_eq_add_neg]
  have ha : b2 * a2 + -(b0 * a0) + (b0 * a0 + -(b2 * a2)) =
      (b2 * a2 + -(b2 * a2)) + (-(b0 * a0) + b0 * a0) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem bfDensity_flat_zero (b : Int) : bfDensity b 0 = 0 :=
  Int.mul_zero b

theorem bfDensity_zero_flux_zero (f : Int) : bfDensity 0 f = 0 :=
  Int.zero_mul f

theorem bfDensity_bilinear_left (b1 b2 f : Int) :
    bfDensity (b1 + b2) f = bfDensity b1 f + bfDensity b2 f :=
  Int.add_mul b1 b2 f

theorem bfDensity_bilinear_right (b f1 f2 : Int) :
    bfDensity b (f1 + f2) = bfDensity b f1 + bfDensity b f2 :=
  Int.mul_add b f1 f2

theorem vertexDiv3_sign_flip (s1 j1 s2 j2 s3 j3 : Int) :
    vertexDiv3 (-s1) j1 (-s2) j2 (-s3) j3 = -vertexDiv3 s1 j1 s2 j2 s3 j3 := by
  dsimp [vertexDiv3]
  rw [Int.neg_mul, Int.neg_mul, Int.neg_mul, Int.neg_add, Int.neg_add]

theorem vertexDiv3_current_flip (s1 j1 s2 j2 s3 j3 : Int) :
    vertexDiv3 s1 (-j1) s2 (-j2) s3 (-j3) = -vertexDiv3 s1 j1 s2 j2 s3 j3 := by
  dsimp [vertexDiv3]
  rw [Int.mul_neg, Int.mul_neg, Int.mul_neg, Int.neg_add, Int.neg_add]

theorem vertexDiv3_linear_add (s1 s2 s3 j1 j2 j3 k1 k2 k3 : Int) :
    vertexDiv3 s1 (j1 + k1) s2 (j2 + k2) s3 (j3 + k3) =
      vertexDiv3 s1 j1 s2 j2 s3 j3 + vertexDiv3 s1 k1 s2 k2 s3 k3 := by
  dsimp [vertexDiv3]
  rw [Int.mul_add, Int.mul_add, Int.mul_add]
  ac_rfl

theorem baryon_uud_proton_charge_3x : triBaryonCharge 2 2 (-1) = (3 : Int) := rfl

theorem baryon_udd_neutron_charge_3x : triBaryonCharge 2 (-1) (-1) = (0 : Int) := rfl

theorem baryon_charge_conjugate (q1 q2 q3 : Int) :
    triBaryonCharge (-q1) (-q2) (-q3) = -triBaryonCharge q1 q2 q3 := by
  dsimp [triBaryonCharge]
  rw [Int.neg_add, Int.neg_add]

theorem incidence_sum_zero (s : Int) : s + (-s) = 0 :=
  Int.add_right_neg s

theorem edgeNet_nonneg_of_le (s t : Int) (h : t <= s) : 0 <= edgeNet s t :=
  Int.sub_nonneg.mpr h

theorem junction_kirchhoff_balance (j1 j2 j3 jext : Int) (h : j1 + j2 + j3 = jext) :
    vertexDiv3 (-1) j1 (-1) j2 (-1) j3 + jext = 0 := by
  dsimp [vertexDiv3]
  rw [← h]
  have hm : ∀ x : Int, (-1 : Int) * x = -x := fun x => by
    rw [Int.neg_mul, Int.one_mul]
  rw [hm j1, hm j2, hm j3]
  have ha : -j1 + -j2 + -j3 + (j1 + j2 + j3) =
      (-j1 + j1) + (-j2 + j2) + (-j3 + j3) := by ac_rfl
  rw [ha, Int.add_left_neg, Int.add_left_neg, Int.add_left_neg, Int.add_zero, Int.add_zero]

end HadronBFNetworkHolonomy

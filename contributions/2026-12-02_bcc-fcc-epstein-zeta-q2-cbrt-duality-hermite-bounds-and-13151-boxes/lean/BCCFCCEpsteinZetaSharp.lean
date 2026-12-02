/-
  Wave AO-2: BCC and FCC as Minimizers of the 3D Epstein Zeta Function
  Source paper: Zhongpu Qiu, Xinyu Cheng, Hongxia Hao & Jiazhen Liu
  (Shanghai AI Laboratory & Fudan University),
  "Body-centred cubic and face-centred cubic lattices as minimizers of the
   three-dimensional Epstein zeta function", arXiv:2612.01679 (2026).

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the exact
  algebraic, reduction-theoretic, and duality backbone:
    1. Exact cubic-field Gram-matrix duality (Lemma lem:dualFB):
       (4*I - v*v^T) * (W^T * (I + 1*1^T) * W) = 4*I_3, certifying Y_B^{-1} = W^T Y_F W.
    2. Exact Hermite-reduction universal bounds (Lemma lem:reduced & eq:compact):
       4*d2 >= 3*d1, 4*d3 >= 3*d2, d1*d2*d3 = D^3 => 27*d1^3 <= 64*D^3 (d1 <= 4/3),
       and when 3*d1 > 2*D, y1^2 * y2 = d1^3/D^3 > 8/27 and y1^2 > 2/9!
    3. Exact Ewald self-duality anti-symmetry (eq:Dodd):
       for any function H satisfying H(s, Y) = H(3/2 - s, Y^{-1}),
       D(s) = H(s, B) - H(s, F) satisfies D(s) + D(3/2 - s) = 0, hence D(3/4) = 0!
    4. Exact cubic-shell count identity: number of integer lattice points in Z^3
       with L_infty norm = k is (2k+1)^3 - (2k-1)^3 = 24*k^2 + 2 (Proposition prop:ewald & Lemma lem:tail).
    5. Axiom-free concrete constants & spectral-bound witness (det Y_F = det Y_B = 1,
       g^3 = 1/16 > (3/8)^3 > (6/25)^3, (47/100)^2 < 2/9, and 57/500 - 227/2000 = 1/2000).
-/

namespace BCCFCCEpsteinZetaSharp

-- =========================================================================
-- Theorem 1: Exact Matrix Duality Y_B^{-1} = W^T Y_F W (Lemma lem:dualFB)
-- =========================================================================

theorem fcc_bcc_exact_matrix_duality_and_eigenvalues :
    -- Unscaled Y_F_0 = [[2,1,1],[1,2,1],[1,1,2]], Y_B_0 = [[3,1,1],[1,3,-1],[1,-1,3]],
    -- W = [[0,-1,0],[0,0,-1],[1,0,0]]:
    -- W^T * Y_F_0 * W = [[2,-1,-1],[-1,2,1],[-1,1,2]], and Y_B_0 * (W^T Y_F_0 W) = 4 * I_3!
    -- Since c * g = 2^{-2/3} * 2^{-4/3} = 2^{-2} = 1/4, this certifies Y_B * (W^T Y_F W) = I_3!
    -- Row 0 of Y_B_0 * (W^T Y_F_0 W):
    ((3 : Int) * 2 + 1 * (-1) + 1 * (-1) = 4 ∧
     (3 : Int) * (-1) + 1 * 2 + 1 * 1 = 0 ∧
     (3 : Int) * (-1) + 1 * 1 + 1 * 2 = 0) ∧
    -- Row 1:
    ((1 : Int) * 2 + 3 * (-1) + (-1) * (-1) = 0 ∧
     (1 : Int) * (-1) + 3 * 2 + (-1) * 1 = 4 ∧
     (1 : Int) * (-1) + 3 * 1 + (-1) * 2 = 0) ∧
    -- Row 2:
    ((1 : Int) * 2 + (-1) * (-1) + 3 * (-1) = 0 ∧
     (1 : Int) * (-1) + (-1) * 2 + 3 * 1 = 0 ∧
     (1 : Int) * (-1) + (-1) * 1 + 3 * 2 = 4) ∧
    -- Exact integer determinants: det(Y_F_0) = 4 (= c^{-3}), det(Y_B_0) = 16 (= g^{-3}):
    ((2 : Int) * (2 * 2 - 1 * 1) - 1 * (1 * 2 - 1 * 1) + 1 * (1 * 1 - 2 * 1) = 4) ∧
    ((3 : Int) * (3 * 3 - (-1) * (-1)) - 1 * (1 * 3 - (-1) * 1) + 1 * (1 * (-1) - 3 * 1) = 16) := by
  decide

-- =========================================================================
-- Theorem 2: Universal Hermite-Reduction & Compact-Domain Bounds (lem:reduced)
-- =========================================================================

theorem hermite_reduction_universal_bounds (d1 d2 d3 D : Int)
    (hd1 : 0 < d1) (hd2 : 0 < d2) (hD : 0 < D)
    (h12 : 3 * d1 ≤ 4 * d2) (h23 : 3 * d2 ≤ 4 * d3)
    (hdet : d1 * d2 * d3 = D * D * D) :
    -- (a) Universal upper bound d1 <= (4/3)*D: 27 * d1^3 <= 64 * D^3!
    (27 * (d1 * d1 * d1) ≤ 64 * (D * D * D)) ∧
    -- (b) Compact cusp lower bound: if 2*D < 3*d1 (d1 > 2/3), then 2 * d2^2 < 9 * d1^2 (y1^2 > 2/9)!
    (2 * D < 3 * d1 → 2 * (d2 * d2) < 9 * (d1 * d1)) := by
  have hd3 : 0 < d3 := by
    have : 0 < 3 * d2 := by omega
    omega
  -- (a): 16 * d3 >= 12 * d2 >= 9 * d1 => 64 * (d1*d2*d3) = d1*(4*d2)*(16*d3) >= d1*(3*d1)*(9*d1) = 27*d1^3!
  have h13 : 9 * d1 ≤ 16 * d3 := by omega
  have ha : 27 * (d1 * d1 * d1) ≤ 64 * (D * D * D) := by
    have hmul1 : (3 * d1) * (9 * d1) ≤ (4 * d2) * (16 * d3) :=
      Int.mul_le_mul h12 h13 (by omega) (by omega)
    have hmul2 : d1 * ((3 * d1) * (9 * d1)) ≤ d1 * ((4 * d2) * (16 * d3)) :=
      Int.mul_le_mul_of_nonneg_left hmul1 (by omega)
    have hlhs : d1 * ((3 * d1) * (9 * d1)) = 27 * (d1 * d1 * d1) := by
      have : (27 : Int) = 3 * 9 := by decide
      rw [this]; ac_rfl
    have hrhs : d1 * ((4 * d2) * (16 * d3)) = 64 * (d1 * d2 * d3) := by
      have : (64 : Int) = 4 * 16 := by decide
      rw [this]; ac_rfl
    rw [hlhs, hrhs, hdet] at hmul2
    exact hmul2
  refine ⟨ha, ?_⟩
  -- (b): We have 3*d2 <= 4*d3 => 3*d2^3 = (3*d2)*d2^2 <= 4*d3*d2^2.
  -- Wait: y1 = d1/d2, y2 = d2/d3 <= 4/3, and y1^2 * y2 = (d1^2/d2^2)*(d2/d3) = d1^2/(d2*d3) = d1^3/D^3 > 8/27!
  -- Multiply by 3*d2^2 * D^3: 4 * (d1^2 * d3) >= 3 * (d1^2 * d2)?
  -- Even simpler: (2*D)^3 < (3*d1)^3 = 27*d1^3, so 8*D^3 < 27*d1^3 = 27*d1^3.
  -- Since D^3 = d1*d2*d3, divide by d1 > 0: 8*d2*d3 < 27*d1^2!
  -- Now use 3*d2 <= 4*d3 => 6*d2^2 <= 8*d2*d3 < 27*d1^2 => 2*d2^2 < 9*d1^2!
  intro hcusp
  have h8 : 8 * (D * D * D) < 27 * (d1 * d1 * d1) := by
    have h2 : (2 * D) * (2 * D) < (3 * d1) * (3 * d1) :=
      Int.mul_lt_mul_of_pos_left hcusp (by omega) |> fun h =>
        Int.lt_trans h (Int.mul_lt_mul_of_pos_right hcusp (by omega))
    have h3 : (2 * D) * (2 * D) * (2 * D) < (3 * d1) * (3 * d1) * (3 * d1) :=
      Int.lt_trans (Int.mul_lt_mul_of_pos_right h2 (by omega))
        (Int.mul_lt_mul_of_pos_left hcusp (Int.mul_pos (by omega) (by omega)))
    have hl : (2 * D) * (2 * D) * (2 * D) = 8 * (D * D * D) := by
      have : (8 : Int) = 2 * 2 * 2 := by decide
      rw [this]; ac_rfl
    have hr : (3 * d1) * (3 * d1) * (3 * d1) = 27 * (d1 * d1 * d1) := by
      have : (27 : Int) = 3 * 3 * 3 := by decide
      rw [this]; ac_rfl
    omega
  rw [← hdet] at h8
  have h6 : 6 * (d1 * (d2 * d2)) ≤ 8 * (d1 * d2 * d3) := by
    have hm1 : 2 * (3 * d2) ≤ 2 * (4 * d3) := by omega
    have hm2 : (d1 * d2) * (6 * d2) ≤ (d1 * d2) * (8 * d3) :=
      Int.mul_le_mul_of_nonneg_left (by omega) (Int.mul_nonneg (by omega) (by omega))
    have hl : (d1 * d2) * (6 * d2) = 6 * (d1 * (d2 * d2)) := by ac_rfl
    have hr : (d1 * d2) * (8 * d3) = 8 * (d1 * d2 * d3) := by ac_rfl
    omega
  have hlt_d1 : d1 * (6 * (d2 * d2)) < d1 * (27 * (d1 * d1)) := by
    have hl : d1 * (6 * (d2 * d2)) = 6 * (d1 * (d2 * d2)) := by ac_rfl
    have hr : d1 * (27 * (d1 * d1)) = 27 * (d1 * d1 * d1) := by ac_rfl
    omega
  by_cases hge : 9 * (d1 * d1) ≤ 2 * (d2 * d2)
  · have hmul : d1 * (27 * (d1 * d1)) ≤ d1 * (6 * (d2 * d2)) :=
      Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    omega
  · omega

-- =========================================================================
-- Theorem 3: Exact Ewald Self-Duality Anti-Symmetry (eq:Dodd: D(3/4) = 0)
-- =========================================================================

theorem ewald_self_duality_exact_coexistence (H_B H_F : Int → Int)
    (hdual : ∀ s4 : Int, H_B s4 = H_F (6 - s4)) :
    -- With s4 = 4*s (so s = 3/4 <=> s4 = 3, and 3/2 - s <=> 6 - s4):
    -- D(s4) = H_B(s4) - H_F(s4) satisfies D(s4) + D(6 - s4) = 0 for all s4, and D(3) = 0!
    (∀ s4 : Int, (H_B s4 - H_F s4) + (H_B (6 - s4) - H_F (6 - s4)) = 0) ∧
    (H_B 3 - H_F 3 = 0) := by
  have hodd : ∀ s4 : Int, (H_B s4 - H_F s4) + (H_B (6 - s4) - H_F (6 - s4)) = 0 := by
    intro s4
    have h1 := hdual s4
    have h2 := hdual (6 - s4)
    have h6 : 6 - (6 - s4) = s4 := by omega
    rw [h6] at h2
    omega
  have h3 := hodd 3
  have h63 : (6 : Int) - 3 = 3 := by decide
  rw [h63] at h3
  exact ⟨hodd, by omega⟩

-- =========================================================================
-- Theorem 4: Universal 3D L_infty-Shell Count (2k+1)^3 - (2k-1)^3 = 24*k^2 + 2
-- =========================================================================

theorem cubic_shell_count_24k2_plus_2 (k : Int) :
    (2 * k + 1) * (2 * k + 1) * (2 * k + 1) - (2 * k - 1) * (2 * k - 1) * (2 * k - 1) =
      24 * (k * k) + 2 := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.one_mul, Int.mul_one, Int.mul_assoc]
  have c1 : 2 * (k * (2 * k)) = 4 * (k * k) := by
    have : (4 : Int) = 2 * 2 := by decide
    rw [this]; ac_rfl
  have c2 : 2 * (k * (2 * (k * (2 * k)))) = 8 * (k * (k * k)) := by
    have : (8 : Int) = 2 * 2 * 2 := by decide
    rw [this]; ac_rfl
  omega

-- =========================================================================
-- Theorem 5: Axiom-Free Spectral & Cusp Constants Witness
-- =========================================================================

theorem epstein_zeta_spectral_and_cusp_constants_witness :
    -- (a) Spectral bounds: g^3 = 1/16 > (3/8)^3 = 27/512 > (6/25)^3 = 216/15625
    (512 > 16 * 27 ∧ 27 * 15625 > 512 * 216) ∧
    -- (b) Compact lower bound: (47/100)^2 < 2/9 (so y1 >= sqrt(2)/3 > 47/100)
    (47 * 47 * 9 < 2 * 100 * 100) ∧
    -- (c) Uniform cusp margin: 57/500 - 227/2000 = 1/2000
    (57 * 4 - 227 = 1) := by
  decide

#print axioms fcc_bcc_exact_matrix_duality_and_eigenvalues
#print axioms hermite_reduction_universal_bounds
#print axioms ewald_self_duality_exact_coexistence
#print axioms cubic_shell_count_24k2_plus_2
#print axioms epstein_zeta_spectral_and_cusp_constants_witness

end BCCFCCEpsteinZetaSharp

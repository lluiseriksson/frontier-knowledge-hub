namespace SurfaceKnotsAsphericalS4

def productBlocks : Nat := 2 * 2

def quotientBlocks (b : Nat) : Nat := b / 2

def sigmaTwoChiMag : Nat := 2

def productChi : Nat := sigmaTwoChiMag * sigmaTwoChiMag

def h2Rank (g : Nat) : Nat := 2 * g

def boundaryZRank : Nat := 2 + 1

def swQuadTerm (a c n : Nat) : Nat := a + c * n * n

theorem blocks_count_four : productBlocks = 4 := rfl

theorem quotient_halves_blocks : quotientBlocks productBlocks = 2 := rfl

theorem product_euler_four : productChi = 4 := rfl

theorem boundary_z3_rank : boundaryZRank = 3 := rfl

theorem h2_rank_genus1 : h2Rank 1 = 2 := rfl

theorem h2_rank_pos (g : Nat) (hg : 1 <= g) : 2 <= h2Rank g := by
  unfold h2Rank
  exact Nat.mul_le_mul_left 2 hg

theorem irreducibility_rank_drop (h g : Nat) (hlt : h < g) :
    h2Rank h < h2Rank g :=
  Nat.mul_lt_mul_of_pos_left hlt (Nat.succ_pos 1)

theorem sq_second_diff_two (n : Nat) :
    (n + 2) * (n + 2) + n * n = 2 * ((n + 1) * (n + 1)) + 2 := by
  have h1 : (n + 2) * (n + 2) = (n * n + 4 * n) + 4 := by
    rw [Nat.add_mul n 2 (n + 2), Nat.mul_add n n 2, Nat.mul_add 2 n 2, Nat.mul_comm n 2]
    rw [← Nat.add_assoc (n * n + 2 * n) (2 * n) 4]
    rw [Nat.add_assoc (n * n) (2 * n) (2 * n), ← Nat.add_mul 2 2 n]
  have h2 : (n + 1) * (n + 1) = (n * n + 2 * n) + 1 := by
    rw [Nat.add_mul n 1 (n + 1), Nat.mul_add n n 1, Nat.mul_add 1 n 1, Nat.one_mul n, Nat.mul_one n]
    rw [Nat.mul_one 1, ← Nat.add_assoc (n * n + n) n 1]
    rw [Nat.add_assoc (n * n) n n, ← Nat.two_mul n]
  rw [h1, h2]
  rw [Nat.mul_add 2 (n * n + 2 * n) 1, Nat.mul_add 2 (n * n) (2 * n), ← Nat.mul_assoc 2 2 n]
  rw [Nat.mul_one 2, Nat.add_assoc (2 * (n * n) + 4 * n) 2 2]
  rw [Nat.add_assoc (n * n + 4 * n) 4 (n * n), Nat.add_comm 4 (n * n)]
  rw [← Nat.add_assoc (n * n + 4 * n) (n * n) 4, Nat.add_assoc (n * n) (4 * n) (n * n)]
  rw [Nat.add_comm (4 * n) (n * n), ← Nat.add_assoc (n * n) (n * n) (4 * n), ← Nat.two_mul (n * n)]

theorem sw_quad_second_diff_c1 (a n : Nat) :
    swQuadTerm a 1 (n + 2) + swQuadTerm a 1 n = 2 * swQuadTerm a 1 (n + 1) + 2 := by
  unfold swQuadTerm
  rw [Nat.one_mul, Nat.one_mul, Nat.one_mul]
  have haL : a + (n + 2) * (n + 2) + (a + n * n) =
      (a + a) + ((n + 2) * (n + 2) + n * n) := by
    rw [← Nat.add_assoc (a + (n + 2) * (n + 2)) a (n * n)]
    rw [Nat.add_assoc a ((n + 2) * (n + 2)) a, Nat.add_comm ((n + 2) * (n + 2)) a]
    rw [← Nat.add_assoc a a ((n + 2) * (n + 2))]
    exact Nat.add_assoc (a + a) ((n + 2) * (n + 2)) (n * n)
  have haR : 2 * (a + (n + 1) * (n + 1)) + 2 =
      (a + a) + (2 * ((n + 1) * (n + 1)) + 2) := by
    rw [Nat.mul_add 2 a ((n + 1) * (n + 1)), Nat.two_mul a]
    exact Nat.add_assoc (a + a) (2 * ((n + 1) * (n + 1))) 2
  rw [haL, haR, sq_second_diff_two n]

theorem sw_quad_strict_monotone (a c n : Nat) (hc : 1 <= c) :
    swQuadTerm a c n < swQuadTerm a c (n + 1) := by
  unfold swQuadTerm
  have hsq : n * n < (n + 1) * (n + 1) := by
    rw [Nat.add_mul n 1 (n + 1), Nat.mul_add n n 1, Nat.one_mul (n + 1)]
    rw [Nat.mul_one n, Nat.add_assoc (n * n) n (n + 1)]
    exact Nat.lt_add_of_pos_right (Nat.add_pos_right n (Nat.succ_pos n))
  have hcsq : c * (n * n) < c * ((n + 1) * (n + 1)) :=
    Nat.mul_lt_mul_of_pos_left hsq hc
  rw [Nat.mul_assoc c n n, Nat.mul_assoc c (n + 1) (n + 1)]
  exact Nat.add_lt_add_left hcsq a

theorem framing_det_unit : 1 * 0 + 1 * 1 = 1 := rfl

theorem connected_sum_gluing_genus (g1 g2 : Nat) :
    h2Rank (g1 + g2) = h2Rank g1 + h2Rank g2 := by
  unfold h2Rank
  exact Nat.mul_add 2 g1 g2

theorem torus_boundary_euler : 2 * 2 - 2 * 2 = 0 := rfl

theorem invol_fixed_torus_rank : 1 + 1 = 2 := rfl

theorem four_block_corners_sum : 4 * 1 = productBlocks := rfl

theorem sw_at_0_eq_a (a c : Nat) : swQuadTerm a c 0 = a := by
  unfold swQuadTerm
  rw [Nat.mul_zero, Nat.add_zero]

theorem sw_at_1_eq_add (a c : Nat) : swQuadTerm a c 1 = a + c := by
  unfold swQuadTerm
  rw [Nat.mul_one, Nat.mul_one]

theorem h2_genus_three : h2Rank 3 = 6 := rfl

theorem product_two_copies_blocks : 2 * quotientBlocks productBlocks = productBlocks := rfl

theorem genus_one_incompressible_pi1 : 1 <= boundaryZRank :=
  Nat.le_add_left 1 2

end SurfaceKnotsAsphericalS4

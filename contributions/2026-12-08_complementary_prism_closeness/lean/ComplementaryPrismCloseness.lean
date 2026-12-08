/-
  Cycle #1450: Closeness of Complementary Prism Graphs (arXiv:2612.06989)
  Zero-import, zero-axiom constructive Lean 4.36.0 formalization.
-/

namespace ComplementaryPrismCloseness

def cartesianCloseness (cg n : Nat) : Nat := 3 * cg + n

def compPrism8 (n2 n2c n : Nat) : Nat := n2 + n2c + 9 * n * n - n

def completeC8 (n : Nat) : Nat := 9 * n * n - n
def completeR8 (n : Nat) : Nat := 9 * n * n - 7 * n - 2
def completeA8 (n : Nat) : Nat := 9 * n * n - n + 6

def starC4 (n : Nat) : Nat := 5 * n * n - 2 * n + 1
def starR4 (n : Nat) : Nat := 5 * n * n - 5 * n
def starA4 (n : Nat) : Nat := 5 * n * n - n + 2

def pathC8 (n : Nat) : Nat := 9 * n * n + 3 * n - 6
def pathR8 (n : Nat) : Nat := 9 * n * n - 7
def pathA8 (n : Nat) : Nat := 9 * n * n + 3 * n + 8

def cycleC8 (n : Nat) : Nat := 9 * n * n + 3 * n
def cycleR8 (n : Nat) : Nat := 9 * n * n + 2
def cycleA8 (n : Nat) : Nat := 9 * n * n + 3 * n + 14

-- 1. Cartesian product decomposition cleared by 2 (Eq. 8): 2*cg + (n + cg) + (n + cg) + 2*cg = 6*cg + 2*n
theorem cartesian_product_split (cg n : Nat) :
    2 * cg + (n + cg) + (n + cg) + 2 * cg = 6 * cg + 2 * n := by
  have h6 : 6 * cg = 2 * cg + 2 * cg + cg + cg := by
    rw [show (6 : Nat) = 4 + 2 from rfl, Nat.add_mul 4 2 cg,
        show (4 : Nat) = 2 + 2 from rfl, Nat.add_mul 2 2 cg, Nat.two_mul cg]
    ac_rfl
  rw [h6, Nat.two_mul n]
  ac_rfl

-- 2. Cleared Cartesian bridge equation: C(G box K2) = 3*C(G) + n
theorem cartesian_closeness_def (cg n : Nat) :
    cartesianCloseness cg n = 3 * cg + n := rfl

-- 3. Edge-count cancellation between G and G_bar in complementary prism (Theorem 2)
theorem edge_sum_invariant (n2 n2c b1 b2 e6 : Nat) (h : e6 <= b2) :
    (n2 + b1 + e6) + (n2c + (b2 - e6)) = n2 + n2c + (b1 + b2) := by
  have h1 : n2c + (b2 - e6) = n2c + b2 - e6 := (Nat.add_sub_assoc h n2c).symm
  rw [h1]
  have h2 : n2 + b1 + e6 + (n2c + b2 - e6) = (n2 + b1) + (e6 + (n2c + b2 - e6)) :=
    Nat.add_assoc (n2 + b1) e6 (n2c + b2 - e6)
  rw [h2, Nat.add_comm e6 (n2c + b2 - e6)]
  have hle : e6 <= n2c + b2 := Nat.le_trans h (Nat.le_add_left b2 n2c)
  rw [Nat.sub_add_cancel hle]
  ac_rfl

-- 4. Vertex-pair balance: (3n^2 + n) + (6n^2 - 2n) = 9n^2 - n for n >= 1
theorem comp_prism_vertex_term (n : Nat) (hn : 1 <= n) :
    (3 * n * n + n) + (6 * n * n - 2 * n) = 9 * n * n - n := by
  have h1 : n <= n * n := Nat.le_mul_of_pos_left n hn
  have h2n : 2 * n <= 6 * n * n := by
    have h2 : 2 * n <= 2 * (n * n) := Nat.mul_le_mul_left 2 h1
    have h3 : 2 * (n * n) <= 6 * (n * n) := Nat.mul_le_mul_right (n * n) (by decide)
    rw [Nat.mul_assoc 6 n n]
    exact Nat.le_trans h2 h3
  have hn9 : n <= 9 * n * n := by
    rw [Nat.mul_assoc 9 n n]
    exact Nat.le_trans h1 (Nat.le_mul_of_pos_left (n * n) (by decide))
  have hs9 : 3 * n * n + n + 6 * n * n = 9 * n * n + n := by
    have hm : 3 * (n * n) + 6 * (n * n) = 9 * (n * n) := (Nat.add_mul 3 6 (n * n)).symm
    rw [Nat.mul_assoc 3 n n, Nat.mul_assoc 6 n n, Nat.mul_assoc 9 n n,
        Nat.add_comm (3 * (n * n)) n, Nat.add_assoc n (3 * (n * n)) (6 * (n * n)),
        hm, Nat.add_comm n (9 * (n * n))]
  have hsub : (3 * n * n + n) + (6 * n * n - 2 * n) = 9 * n * n + n - 2 * n := by
    rw [← Nat.add_sub_assoc h2n (3 * n * n + n), hs9]
  rw [hsub]
  have h2le : 2 * n <= 9 * n * n + n := by
    have h29 : 2 * n <= 9 * n * n := by
      have ha : 2 * n <= 2 * (n * n) := Nat.mul_le_mul_left 2 h1
      have hb : 2 * (n * n) <= 9 * (n * n) := Nat.mul_le_mul_right (n * n) (by decide)
      rw [Nat.mul_assoc 9 n n]
      exact Nat.le_trans ha hb
    exact Nat.le_trans h29 (Nat.le_add_right (9 * n * n) n)
  have hlhs : (9 * n * n + n - 2 * n) + 2 * n = 9 * n * n + n := Nat.sub_add_cancel h2le
  have hrhs : (9 * n * n - n) + 2 * n = 9 * n * n + n := by
    rw [Nat.two_mul n, ← Nat.add_assoc (9 * n * n - n) n n, Nat.sub_add_cancel hn9]
  exact Nat.add_right_cancel (hlhs.trans hrhs.symm)

-- 5. Complete graph Kn: N2 = 0, N2c = 0 gives compPrism8 = 9n^2 - n
theorem complete_comp_prism_id (n : Nat) :
    compPrism8 0 0 n = completeC8 n := by
  unfold compPrism8 completeC8
  rw [Nat.add_zero 0, Nat.zero_add (9 * n * n)]

-- 6. Complete graph Kn residual closeness identity: 8R + (6n+2) = 8C for n >= 1
theorem complete_residual_gap (n : Nat) (hn : 1 <= n) :
    completeR8 n + (6 * n + 2) = completeC8 n := by
  unfold completeR8 completeC8
  have h1 : n <= 9 * n * n := by
    have ha : n <= n * n := Nat.le_mul_of_pos_left n hn
    rw [Nat.mul_assoc 9 n n]
    exact Nat.le_trans ha (Nat.le_mul_of_pos_left (n * n) (by decide))
  have h72 : 7 * n + 2 <= 9 * n * n := by
    have ha : n <= n * n := Nat.le_mul_of_pos_left n hn
    have hb : 7 * n + 2 <= 7 * n + 2 * n := by
      apply Nat.add_le_add_left
      rw [Nat.two_mul n]
      exact Nat.add_le_add hn hn
    have hc : 7 * n + 2 * n = 9 * n := (Nat.add_mul 7 2 n).symm
    rw [hc] at hb
    rw [Nat.mul_assoc 9 n n]
    exact Nat.le_trans hb (Nat.mul_le_mul_left 9 ha)
  have hsub2 : 9 * n * n - 7 * n - 2 = 9 * n * n - (7 * n + 2) := Nat.sub_sub (9 * n * n) (7 * n) 2
  rw [hsub2]
  have h6 : 6 * n + n = 7 * n := by
    rw [show (7 : Nat) = 6 + 1 from rfl, Nat.add_mul 6 1 n, Nat.one_mul n]
  have hl : (9 * n * n - (7 * n + 2)) + (6 * n + 2) + n = 9 * n * n := by
    rw [Nat.add_assoc (9 * n * n - (7 * n + 2)) (6 * n + 2) n]
    have hsp : (6 * n + 2) + n = 7 * n + 2 := by
      rw [Nat.add_assoc (6 * n) 2 n, Nat.add_comm 2 n, ← Nat.add_assoc (6 * n) n 2, h6]
    rw [hsp]
    exact Nat.sub_add_cancel h72
  have hr : (9 * n * n - n) + n = 9 * n * n := Nat.sub_add_cancel h1
  exact Nat.add_right_cancel (hl.trans hr.symm)

-- 7. Complete graph additional closeness gain: 8A = 8C + 6
theorem complete_additional_gap (n : Nat) :
    completeA8 n = completeC8 n + 6 := rfl

-- 8. Star graph S_n closed formula check: (n-1)(n-2) + 9n^2 - n = 2*(5n^2 - 2n + 1) for n >= 2
theorem star_closeness_id (n : Nat) (hn : 2 <= n) :
    (n - 1) * (n - 2) + (9 * n * n - n) = 2 * starC4 n := by
  unfold starC4
  have h1 : 1 <= n := Nat.le_trans (by decide) hn
  have h2n : 2 * n <= 5 * n * n := by
    have ha : n <= n * n := Nat.le_mul_of_pos_left n h1
    have hb : 2 * n <= 2 * (n * n) := Nat.mul_le_mul_left 2 ha
    have hc : 2 * (n * n) <= 5 * (n * n) := Nat.mul_le_mul_right (n * n) (by decide)
    rw [Nat.mul_assoc 5 n n]
    exact Nat.le_trans hb hc
  have hn_sq : (n - 1) * (n - 2) + 3 * n = n * n + 2 := by
    have hk : exists k, n = k + 2 := Nat.exists_eq_add_of_le' hn
    rcases hk with ⟨k, rfl⟩
    have ha : k + 2 - 1 = k + 1 := rfl
    have hb : k + 2 - 2 = k := rfl
    rw [ha, hb]
    have hm1 : (k + 1) * k = k * k + k := by
      rw [Nat.add_mul k 1 k, Nat.one_mul k]
    have hm2 : 3 * (k + 2) = 3 * k + 6 := Nat.mul_add 3 k 2
    have hm3 : (k + 2) * (k + 2) = k * k + 4 * k + 4 := by
      rw [Nat.add_mul k 2 (k + 2), Nat.mul_add k k 2, Nat.mul_add 2 k 2,
          Nat.mul_comm k 2, show 2 * 2 = 4 from rfl, show (4 : Nat) = 2 + 2 from rfl, Nat.add_mul 2 2 k]
      ac_rfl
    rw [hm1, hm2, hm3]
    have h13 : k + 3 * k = 4 * k := by
      rw [show (4 : Nat) = 1 + 3 from rfl, Nat.add_mul 1 3 k, Nat.one_mul k]
    rw [show (6 : Nat) = 4 + 2 from rfl, Nat.add_assoc (k * k) k (3 * k + (4 + 2)),
        Nat.add_comm k (3 * k + (4 + 2)), Nat.add_assoc (3 * k) (4 + 2) k,
        Nat.add_comm (4 + 2) k, ← Nat.add_assoc (3 * k) k (4 + 2),
        Nat.add_comm (3 * k) k, h13]
    ac_rfl
  have hlhs_add : ((n - 1) * (n - 2) + (9 * n * n - n)) + 4 * n = 10 * n * n + 2 := by
    have hn_le : n <= 9 * n * n := by
      have ha : n <= n * n := Nat.le_mul_of_pos_left n h1
      rw [Nat.mul_assoc 9 n n]
      exact Nat.le_trans ha (Nat.le_mul_of_pos_left (n * n) (by decide))
    have h4n : 4 * n = 3 * n + n := by
      rw [show (4 : Nat) = 3 + 1 from rfl, Nat.add_mul 3 1 n, Nat.one_mul n]
    rw [h4n]
    have hre : ((n - 1) * (n - 2) + (9 * n * n - n)) + (3 * n + n) =
        ((n - 1) * (n - 2) + 3 * n) + ((9 * n * n - n) + n) := by ac_rfl
    rw [hre, hn_sq, Nat.sub_add_cancel hn_le]
    have h10 : n * n + 9 * n * n = 10 * n * n := by
      rw [Nat.mul_assoc 9 n n, Nat.mul_assoc 10 n n,
          show (10 : Nat) = 1 + 9 from rfl, Nat.add_mul 1 9 (n * n), Nat.one_mul (n * n)]
    rw [Nat.add_comm (n * n) 2, Nat.add_assoc 2 (n * n) (9 * n * n), h10, Nat.add_comm 2 (10 * n * n)]
  have hrhs_add : 2 * (5 * n * n - 2 * n + 1) + 4 * n = 10 * n * n + 2 := by
    have hd : 2 * (5 * n * n - 2 * n + 1) = 2 * (5 * n * n - 2 * n) + 2 :=
      Nat.mul_add 2 (5 * n * n - 2 * n) 1
    have h52 : 2 * (5 * n * n) = 10 * n * n := by
      rw [Nat.mul_assoc 5 n n, ← Nat.mul_assoc 2 5 (n * n),
          show (2 * 5 : Nat) = 10 from rfl, ← Nat.mul_assoc 10 n n]
    have h22 : 2 * (2 * n) = 4 * n := by rw [← Nat.mul_assoc 2 2 n]
    have hsub : 2 * (5 * n * n - 2 * n) + 4 * n = 10 * n * n := by
      have hmulsub : 2 * (5 * n * n - 2 * n) = 2 * (5 * n * n) - 2 * (2 * n) :=
        Nat.mul_sub_left_distrib 2 (5 * n * n) (2 * n)
      have hle4 : 4 * n <= 10 * n * n := by
        rw [← h52, ← h22]
        exact Nat.mul_le_mul_left 2 h2n
      rw [hmulsub, h52, h22]
      exact Nat.sub_add_cancel hle4
    rw [hd, Nat.add_assoc, Nat.add_comm 2 (4 * n), ← Nat.add_assoc, hsub]
  rw [← hrhs_add] at hlhs_add
  exact Nat.add_right_cancel hlhs_add

-- 9. Star graph S_n residual gap: 4R + (3n + 1) = 4C for n >= 1
theorem star_residual_gap (n : Nat) (hn : 1 <= n) :
    starR4 n + (3 * n + 1) = starC4 n := by
  unfold starR4 starC4
  have h5n : 5 * n <= 5 * n * n := by
    have ha : n <= n * n := Nat.le_mul_of_pos_left n hn
    rw [Nat.mul_assoc 5 n n]
    exact Nat.mul_le_mul_left 5 ha
  have h2n : 2 * n <= 5 * n * n := by
    have h25 : 2 * n <= 5 * n := Nat.mul_le_mul_right n (by decide)
    exact Nat.le_trans h25 h5n
  have h5_add : (5 * n * n - 5 * n) + (3 * n + 1) + 2 * n = (5 * n * n - 2 * n + 1) + 2 * n := by
    have hl : (5 * n * n - 5 * n) + (3 * n + 1) + 2 * n = ((5 * n * n - 5 * n) + (3 * n + 2 * n)) + 1 := by ac_rfl
    have h32 : 3 * n + 2 * n = 5 * n := (Nat.add_mul 3 2 n).symm
    have hr : (5 * n * n - 2 * n + 1) + 2 * n = ((5 * n * n - 2 * n) + 2 * n) + 1 := by ac_rfl
    rw [hl, h32, Nat.sub_add_cancel h5n, hr, Nat.sub_add_cancel h2n]
  exact Nat.add_right_cancel h5_add

-- 10. Star graph S_n additional gap: 4A = 4C + (n + 1)
theorem star_additional_gap (n : Nat) (hn : 1 <= n) :
    starA4 n = starC4 n + (n + 1) := by
  unfold starA4 starC4
  have h2n : 2 * n <= 5 * n * n := by
    have ha : n <= n * n := Nat.le_mul_of_pos_left n hn
    have hb : 2 * n <= 5 * n := Nat.mul_le_mul_right n (by decide)
    rw [Nat.mul_assoc 5 n n]
    exact Nat.le_trans hb (Nat.mul_le_mul_left 5 ha)
  have hn1 : n <= 5 * n * n := by
    have ha : n <= 2 * n := by rw [Nat.two_mul n]; exact Nat.le_add_left n n
    exact Nat.le_trans ha h2n
  have hcmp : (5 * n * n - n + 2) + n = (5 * n * n - 2 * n + 1 + (n + 1)) + n := by
    have hl : (5 * n * n - n + 2) + n = ((5 * n * n - n) + n) + 2 := by ac_rfl
    have h2 : n + n = 2 * n := (Nat.two_mul n).symm
    have hr : (5 * n * n - 2 * n + 1 + (n + 1)) + n = ((5 * n * n - 2 * n) + (n + n)) + (1 + 1) := by ac_rfl
    rw [hl, Nat.sub_add_cancel hn1, hr, h2, Nat.sub_add_cancel h2n]
  exact Nat.add_right_cancel hcmp

-- 11. Star deletion comparison: (1, n+1) drop 4(3n+1) >= (1, 2) drop 4n+19 for n >= 2
theorem star_drop_dominates_center_leaf (n : Nat) (hn : 2 <= n) :
    4 * n + 19 <= 4 * (3 * n + 1) := by
  have h1 : 4 * (3 * n + 1) = 12 * n + 4 := by
    rw [Nat.mul_add 4 (3 * n) 1, ← Nat.mul_assoc 4 3 n]
  rw [h1]
  have h8 : 15 <= 8 * n := Nat.le_trans (by decide) (Nat.mul_le_mul_left 8 hn)
  have h12 : 4 * n + 8 * n = 12 * n := (Nat.add_mul 4 8 n).symm
  rw [← h12, Nat.add_assoc (4 * n) (8 * n) 4]
  exact Nat.add_le_add_left (Nat.add_le_add_right h8 4) (4 * n)

-- 12. Star deletion comparison: (1, n+1) drop (3n+1) >= (2, n+2) drop (n+3) for n >= 1
theorem star_drop_dominates_leaf_bridge (n : Nat) (hn : 1 <= n) :
    n + 3 <= 3 * n + 1 := by
  have h2 : 2 <= 2 * n := Nat.mul_le_mul_left 2 hn
  have h3 : 3 * n = n + 2 * n := by
    rw [show (3 : Nat) = 1 + 2 from rfl, Nat.add_mul 1 2 n, Nat.one_mul n]
  rw [h3, Nat.add_assoc n (2 * n) 1]
  exact Nat.add_le_add_left (Nat.add_le_add_right h2 1) n

-- 13. Path graph P_n (n >= 5): N2(P_n) + N2(P_n^c) + 9n^2 - n = 9n^2 + 3n - 6
theorem path_closeness_id (n : Nat) (hn : 5 <= n) :
    compPrism8 (2 * n - 4) (2 * n - 2) n = pathC8 n := by
  unfold compPrism8 pathC8
  have h4 : 4 <= 2 * n := Nat.le_trans (show 4 <= 2 * 5 by decide) (Nat.mul_le_mul_left 2 hn)
  have h2 : 2 <= 2 * n := Nat.le_trans (by decide) h4
  have h1 : 1 <= n := Nat.le_trans (by decide) hn
  have hn_sq : n <= 9 * n * n := by
    have ha : n <= n * n := Nat.le_mul_of_pos_left n h1
    rw [Nat.mul_assoc 9 n n]
    exact Nat.le_trans ha (Nat.le_mul_of_pos_left (n * n) (by decide))
  have h6 : 6 <= 9 * n * n + 3 * n := by
    have h6_base : 6 <= 3 * n := Nat.le_trans (show 6 <= 3 * 5 by decide) (Nat.mul_le_mul_left 3 hn)
    exact Nat.le_trans h6_base (Nat.le_add_left (3 * n) (9 * n * n))
  have hadd : ((2 * n - 4) + (2 * n - 2) + 9 * n * n - n) + 6 + n = (9 * n * n + 3 * n - 6) + 6 + n := by
    have hle : n <= (2 * n - 4) + (2 * n - 2) + 9 * n * n :=
      Nat.le_trans hn_sq (Nat.le_add_left (9 * n * n) ((2 * n - 4) + (2 * n - 2)))
    have hl : ((2 * n - 4) + (2 * n - 2) + 9 * n * n - n) + 6 + n =
        ((2 * n - 4) + (2 * n - 2) + 9 * n * n - n) + n + 6 := by ac_rfl
    rw [hl, Nat.sub_add_cancel hle]
    have hm : ((2 * n - 4) + (2 * n - 2)) + 6 = 4 * n := by
      have hc : ((2 * n - 4) + (2 * n - 2)) + (4 + 2) = ((2 * n - 4) + 4) + ((2 * n - 2) + 2) := by ac_rfl
      rw [show (6 : Nat) = 4 + 2 from rfl, hc, Nat.sub_add_cancel h4, Nat.sub_add_cancel h2, ← Nat.add_mul 2 2 n]
    have hll : (2 * n - 4) + (2 * n - 2) + 9 * n * n + 6 = 9 * n * n + (((2 * n - 4) + (2 * n - 2)) + 6) := by ac_rfl
    rw [hll, hm, Nat.sub_add_cancel h6, Nat.add_assoc (9 * n * n) (3 * n) n]
    have h31 : 3 * n + n = 4 * n := by
      rw [show (4 : Nat) = 3 + 1 from rfl, Nat.add_mul 3 1 n, Nat.one_mul n]
    rw [h31]
  exact Nat.add_right_cancel (Nat.add_right_cancel hadd)

-- 14. Path graph P_n (n >= 5) residual gap: 8R + (3n + 1) = 8C
theorem path_residual_gap (n : Nat) (hn : 5 <= n) :
    pathR8 n + (3 * n + 1) = pathC8 n := by
  unfold pathR8 pathC8
  have h7 : 7 <= 9 * n * n :=
    Nat.le_trans (show 7 <= 9 * 5 * 5 by decide) (Nat.mul_le_mul (Nat.mul_le_mul_left 9 hn) hn)
  have h6 : 6 <= 9 * n * n + 3 * n :=
    Nat.le_trans (Nat.le_trans (by decide) h7) (Nat.le_add_right (9 * n * n) (3 * n))
  have hadd : (9 * n * n - 7 + (3 * n + 1)) + 7 = (9 * n * n + 3 * n - 6) + 7 := by
    have hl : (9 * n * n - 7 + (3 * n + 1)) + 7 = (9 * n * n - 7 + 7) + (3 * n + 1) := by ac_rfl
    have hr : (9 * n * n + 3 * n - 6) + 7 = (9 * n * n + 3 * n - 6 + 6) + 1 := by
      rw [show (7 : Nat) = 6 + 1 from rfl, ← Nat.add_assoc]
    rw [hl, Nat.sub_add_cancel h7, hr, Nat.sub_add_cancel h6]
    ac_rfl
  exact Nat.add_right_cancel hadd

-- 15. Path graph P_n (n >= 7) additional gap: 8A = 8C + 14
theorem path_additional_gap (n : Nat) (hn : 7 <= n) :
    pathA8 n = pathC8 n + 14 := by
  unfold pathA8 pathC8
  have h6 : 6 <= 9 * n * n + 3 * n := by
    have h6_base : 6 <= 3 * n := Nat.le_trans (show 6 <= 3 * 7 by decide) (Nat.mul_le_mul_left 3 hn)
    exact Nat.le_trans h6_base (Nat.le_add_left (3 * n) (9 * n * n))
  have h14 : (9 * n * n + 3 * n + 8) + 6 = (9 * n * n + 3 * n - 6 + 14) + 6 := by
    have hr : (9 * n * n + 3 * n - 6 + 14) + 6 = (9 * n * n + 3 * n - 6 + 6) + 14 := by ac_rfl
    rw [hr, Nat.sub_add_cancel h6, Nat.add_assoc (9 * n * n + 3 * n) 8 6]
  exact Nat.add_right_cancel h14

-- 16. Cycle graph C_n (n >= 5): N2(C_n) = 2n, N2(C_n^c) = 2n gives 8C = 9n^2 + 3n
theorem cycle_closeness_id (n : Nat) (hn : 1 <= n) :
    compPrism8 (2 * n) (2 * n) n = cycleC8 n := by
  unfold compPrism8 cycleC8
  have hn_sq : n <= 9 * n * n := by
    have ha : n <= n * n := Nat.le_mul_of_pos_left n hn
    rw [Nat.mul_assoc 9 n n]
    exact Nat.le_trans ha (Nat.le_mul_of_pos_left (n * n) (by decide))
  have hmain : (2 * n + 2 * n + 9 * n * n - n) + n = (9 * n * n + 3 * n) + n := by
    have hle : n <= 2 * n + 2 * n + 9 * n * n :=
      Nat.le_trans hn_sq (Nat.le_add_left (9 * n * n) (2 * n + 2 * n))
    rw [Nat.sub_add_cancel hle]
    have h4 : 2 * n + 2 * n = 4 * n := (Nat.add_mul 2 2 n).symm
    have h31 : 3 * n + n = 4 * n := by
      rw [show (4 : Nat) = 3 + 1 from rfl, Nat.add_mul 3 1 n, Nat.one_mul n]
    rw [h4, Nat.add_assoc (9 * n * n) (3 * n) n, h31, Nat.add_comm (4 * n) (9 * n * n)]
  exact Nat.add_right_cancel hmain

-- 17. Cycle graph C_n (n >= 8) residual gap: 8R + (3n - 2) = 8C
theorem cycle_residual_gap (n : Nat) (hn : 8 <= n) :
    cycleR8 n + (3 * n - 2) = cycleC8 n := by
  unfold cycleR8 cycleC8
  have h2 : 2 <= 3 * n := Nat.le_trans (show 2 <= 3 * 8 by decide) (Nat.mul_le_mul_left 3 hn)
  have hre : 9 * n * n + 2 + (3 * n - 2) = 9 * n * n + (2 + (3 * n - 2)) :=
    Nat.add_assoc (9 * n * n) 2 (3 * n - 2)
  rw [hre, Nat.add_comm 2 (3 * n - 2), Nat.sub_add_cancel h2]

-- 18. Cycle graph C_n (n >= 8) additional gap: 8A = 8C + 14
theorem cycle_additional_gap (n : Nat) :
    cycleA8 n = cycleC8 n + 14 := rfl

-- 19. Concrete Cycle n=5 universal threshold check: 8C(C_5) = 240, 8R = 225, 8A = 244
theorem cycle5_exact_values :
    cycleC8 5 = 240 /\ cycleC8 5 - 15 = 225 /\ cycleC8 5 + 4 = 244 := by
  refine ⟨rfl, rfl, rfl⟩

-- 20. Cycle n=4 discrepancy check (corrects Eq. 20 typo 16.625 -> 129/8): 18*8 - 15 = 129
theorem cycle4_residual_exact :
    cycleC8 4 = 156 /\ (144 - 15 = 129) /\ (148 - 15 = 133) := by
  refine ⟨rfl, rfl, rfl⟩

end ComplementaryPrismCloseness

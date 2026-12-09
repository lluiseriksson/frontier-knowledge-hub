/-
  arXiv:2612.10641 — Sharp Penalization for Stochastic Block Model Order Estimation
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SbmSharpPenalization

def twoPairs (n : Int) : Int := n * (n - 1)
def twoInterPairs (na nb : Int) : Int := 2 * na * nb
def penStep (i : Int) : Int := i * (i + 2)
def kbicScore (ll pen : Int) : Int := pen - ll

theorem two_pairs_split_id (na nb : Int) :
    twoPairs (na + nb) = twoPairs na + twoPairs nb + twoInterPairs na nb := by
  unfold twoPairs twoInterPairs
  have h1 : (na + nb) - 1 = (na - 1) + nb := by
    have s1 : (na + nb) - 1 = (na + nb) + -(1 : Int) := Int.sub_eq_add_neg
    have s2 : na - 1 = na + -(1 : Int) := Int.sub_eq_add_neg
    rw [s1, s2, Int.add_assoc na nb (-(1 : Int)), Int.add_comm nb (-(1 : Int))]
    exact (Int.add_assoc na (-(1 : Int)) nb).symm
  rw [h1, Int.add_mul na nb ((na - 1) + nb), Int.mul_add na (na - 1) nb, Int.mul_add nb (na - 1) nb]
  have hnb : nb * (na - 1) + nb * nb = nb * na + nb * (nb - 1) := by
    have s : nb - 1 = nb + -(1 : Int) := Int.sub_eq_add_neg
    have sa : na - 1 = na + -(1 : Int) := Int.sub_eq_add_neg
    rw [sa, s, Int.mul_add nb na (-(1 : Int)), Int.mul_add nb nb (-(1 : Int))]
    rw [Int.add_assoc (nb * na) (nb * -(1 : Int)) (nb * nb)]
    rw [Int.add_comm (nb * -(1 : Int)) (nb * nb), ← Int.add_assoc (nb * na) (nb * nb) (nb * -(1 : Int))]
  rw [hnb, Int.add_assoc (na * (na - 1)) (na * nb) (nb * na + nb * (nb - 1))]
  rw [← Int.add_assoc (na * nb) (nb * na) (nb * (nb - 1))]
  have h2ab : na * nb + nb * na = 2 * na * nb := by
    rw [Int.mul_comm nb na]
    have h11 : (2 : Int) = 1 + 1 := rfl
    rw [Int.mul_assoc 2 na nb, h11, Int.add_mul, Int.one_mul]
  rw [h2ab]
  rw [Int.add_comm (2 * na * nb) (nb * (nb - 1))]
  exact (Int.add_assoc (na * (na - 1)) (nb * (nb - 1)) (2 * na * nb)).symm

theorem two_pairs_zero : twoPairs 0 = 0 := Int.zero_mul _

theorem two_pairs_one : twoPairs 1 = 0 := by
  unfold twoPairs
  rw [Int.sub_self (1 : Int), Int.mul_zero]

theorem two_pairs_nonneg {n : Int} (hn : 1 <= n) : 0 <= twoPairs n := by
  unfold twoPairs
  have h0 : 0 <= n := Int.le_trans (by decide : (0 : Int) <= 1) hn
  exact Int.mul_nonneg h0 (Int.sub_nonneg.mpr hn)

theorem pen_step_sq_identity (i : Int) : penStep i + 1 = (i + 1) * (i + 1) := by
  unfold penStep
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, ← Int.add_assoc i 1 1, Int.mul_add i (i + 1) 1, Int.mul_one]
  rw [Int.mul_add i i 1, Int.mul_one]
  rw [Int.add_mul i 1 (i + 1), Int.one_mul, Int.mul_add i i 1, Int.mul_one]
  exact Int.add_assoc (i * i + i) i 1

theorem pen_step_pos {i : Int} (hi : 1 <= i) : 0 < penStep i := by
  unfold penStep
  have h1 : 0 < i := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hi
  have h2 : 0 < i + 2 := Int.lt_of_lt_of_le (by decide : (0 : Int) < 3) (Int.add_le_add_right hi 2)
  exact Int.mul_pos h1 h2

theorem pen_step_monotone {i j : Int} (hi : 0 <= i) (hij : i <= j) :
    penStep i <= penStep j := by
  unfold penStep
  have h2 : 0 <= j + 2 := Int.add_nonneg (Int.le_trans hi hij) (by decide : (0 : Int) <= 2)
  have m1 : i * (i + 2) <= j * (i + 2) :=
    Int.mul_le_mul_of_nonneg_right hij (Int.add_nonneg hi (by decide : (0 : Int) <= 2))
  have m2 : j * (i + 2) <= j * (j + 2) :=
    Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right hij 2) (Int.le_trans hi hij)
  exact Int.le_trans m1 m2

theorem mle_compl_nonneg {o m : Int} (hom : o <= m) : 0 <= m - o :=
  Int.sub_nonneg.mpr hom

theorem mle_edge_compl_sum (o m : Int) : o + (m - o) = m := by
  rw [Int.add_comm o (m - o), Int.sub_add_cancel]

theorem block_count_conservation (n1 n2 n3 : Int) :
    (n1 + n2) + n3 = n1 + (n2 + n3) := Int.add_assoc n1 n2 n3

theorem inter_pairs_symm (na nb : Int) : twoInterPairs na nb = twoInterPairs nb na := by
  unfold twoInterPairs
  rw [Int.mul_assoc 2 na nb, Int.mul_comm na nb, ← Int.mul_assoc 2 nb na]

theorem kbic_penalty_monotone {ll p1 p2 : Int} (hp : p1 <= p2) :
    kbicScore ll p1 <= kbicScore ll p2 := by
  unfold kbicScore
  exact Int.sub_le_sub_right hp ll

theorem kbic_likelihood_antitone {l1 l2 pen : Int} (hl : l1 <= l2) :
    kbicScore l2 pen <= kbicScore l1 pen := by
  unfold kbicScore
  have hs1 : pen - l2 = pen + -l2 := Int.sub_eq_add_neg
  have hs2 : pen - l1 = pen + -l1 := Int.sub_eq_add_neg
  rw [hs1, hs2]
  exact Int.add_le_add_left (Int.neg_le_neg hl) pen

theorem overfit_gap_positive {penDiff llDiff : Int} (h : llDiff < penDiff) :
    0 < penDiff - llDiff := Int.sub_pos.mpr h

theorem sparsity_rho_scale_nonneg {rho s : Int} (hr : 0 <= rho) (hs : 0 <= s) :
    0 <= rho * s := Int.mul_nonneg hr hs

theorem block_prob_symm (pab pba : Int) (h : pab = pba) : pab - pba = 0 := by
  rw [h, Int.sub_self pba]

theorem edge_count_shift (o1 o2 d : Int) : (o1 + d) - (o2 + d) = o1 - o2 := by
  have ha : (o1 + d) - (o2 + d) = (o1 + d) + -(o2 + d) := Int.sub_eq_add_neg
  have hb : o1 - o2 = o1 + -o2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc o1 d (-o2 + -d)]
  rw [Int.add_comm (-o2) (-d), ← Int.add_assoc d (-d) (-o2), Int.add_right_neg, Int.zero_add]

theorem eps_slack_nonneg {eps logn : Int} (he : 0 <= eps) (hl : 0 <= logn) :
    0 <= eps * logn := Int.mul_nonneg he hl

theorem k_order_pos {k : Int} (hk : 1 <= k) : 0 < k :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hk

theorem sbm_consistency_chain {r1 r2 u : Int} (h1 : r1 <= r2) (h2 : r2 <= u) :
    r1 <= u := Int.le_trans h1 h2

end SbmSharpPenalization

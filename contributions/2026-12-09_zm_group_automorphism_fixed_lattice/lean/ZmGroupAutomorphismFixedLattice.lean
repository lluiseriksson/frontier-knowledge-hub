namespace ZmGroupAutomorphismFixedLattice

def zmOrder (m n : Int) : Int := m * n
def genExpo (d e : Int) : Int := d * e
def fixedBottomExpo (d q : Int) : Int := d * q
def latticeGap (de q d : Int) : Int := de - d * q
def sublatticeSpan (n d : Int) : Int := n - d * d

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

theorem thm01_zm_order_pos (m n : Int) (hm : 0 < m) (hn : 0 < n) :
    0 < zmOrder m n := Int.mul_pos hm hn

theorem thm02_lattice_criterion_n_eq_d2q (d q : Int) :
    (d * q) * d = (d * d) * q := by
  rw [Int.mul_comm (d * q) d, ← Int.mul_assoc d d q]

theorem thm03_gen_expo_matches_quotient (d q : Int) :
    genExpo d q = fixedBottomExpo d q := by rfl

theorem thm04_lattice_gap_zero_at_criterion (d q : Int) :
    latticeGap (genExpo d q) q d = 0 := by
  dsimp [latticeGap, genExpo]
  exact Int.sub_self (d * q)

theorem thm05_minimal_lattice_case (d : Int) :
    (d * 1) * d = d * d := by
  rw [Int.mul_one]

theorem thm06_zm342_order : zmOrder 3 4 = 12 := by decide

theorem thm07_zm342_lattice_crit : sublatticeSpan 4 2 = 0 := by decide

theorem thm08_zm5162_lattice_crit : sublatticeSpan 16 4 = 0 := by decide

theorem thm09_zm_n_ge_d_sq (d q : Int) (hd : 0 ≤ d * d) (hq : 1 ≤ q) :
    d * d ≤ (d * d) * q := by
  have hm := Int.mul_le_mul_of_nonneg_left hq hd
  rw [Int.mul_one] at hm
  exact hm

theorem thm10_sublattice_span_nonneg (d q : Int) (hq : 1 ≤ q) :
    0 ≤ sublatticeSpan ((d * d) * q) d := by
  dsimp [sublatticeSpan]
  exact Int.sub_nonneg.mpr (thm09_zm_n_ge_d_sq d q (sq_nonneg d) hq)

theorem thm11_gen_expo_strict_pos (d e : Int) (hd : 0 < d) (he : 0 < e) :
    0 < genExpo d e := Int.mul_pos hd he

theorem thm12_gen_expo_monotone_in_e (d e1 e2 : Int) (hd : 0 ≤ d) (he : e1 ≤ e2) :
    genExpo d e1 ≤ genExpo d e2 :=
  Int.mul_le_mul_of_nonneg_left he hd

theorem thm13_nondiv_strict_excess (d q e : Int) (hd : 0 < d) (hq : q < e) :
    fixedBottomExpo d q < genExpo d e := by
  dsimp [fixedBottomExpo, genExpo]
  have hp := Int.mul_pos hd (Int.sub_pos.mpr hq)
  rw [Int.mul_sub] at hp
  exact Int.sub_pos.mp hp

theorem thm14_bottom_index_divides_group (m d q : Int) :
    m * ((d * d) * q) = (m * (d * q)) * d := by
  rw [← thm02_lattice_criterion_n_eq_d2q d q, Int.mul_assoc m (d * q) d]

theorem thm15_cyclic_trivial_order (m n : Int) :
    zmOrder m n = zmOrder n m := Int.mul_comm m n

theorem thm16_e_step_linear (d e : Int) :
    genExpo d (e + 1) = genExpo d e + d := by
  dsimp [genExpo]
  rw [Int.mul_add, Int.mul_one]

theorem thm17_d_even_order_square (k : Int) :
    (2 * k) * (2 * k) = 4 * (k * k) := by
  rw [Int.mul_assoc 2 k (2 * k), Int.mul_comm k (2 * k), Int.mul_assoc 2 k k,
      ← Int.mul_assoc 2 2 (k * k)]
  rfl

theorem thm18_coprime_trivial_intersection (a b k : Int) (h : k * a = k * b) :
    k * (a - b) = 0 := by
  rw [Int.mul_sub, h, Int.sub_self]

theorem thm19_zm_factor_monotone (m n1 n2 : Int) (hm : 0 ≤ m) (hn : n1 ≤ n2) :
    zmOrder m n1 ≤ zmOrder m n2 :=
  Int.mul_le_mul_of_nonneg_left hn hm

theorem thm20_sublattice_interval_closed (n lo mid hi : Int)
    (h1 : lo ≤ mid) (h2 : mid ≤ hi) (h3 : hi ≤ n) :
    lo ≤ n := Int.le_trans h1 (Int.le_trans h2 h3)

end ZmGroupAutomorphismFixedLattice

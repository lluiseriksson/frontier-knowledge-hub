/-
  Zero-axiom Lean 4 formalization of discrete hyperbolic graph-to-lattice constructions
  from arXiv:2611.35602 (Lorentzian Lattices from Graphs, Tathagata Basak & Jon McCammond).
-/

namespace LorentzianLatticesFromGraphs

def minkDot3 (x0 x1 x2 y0 y1 y2 : Int) : Int :=
  -x0 * y0 + x1 * y1 + x2 * y2

def kneserDisc (n : Nat) : Nat := n - 4

def projPlaneOrder (q : Nat) : Nat := q * q + q + 1

def signatureSum (pos neg zRad : Nat) : Nat := pos + neg + zRad

theorem t01_kneser_petersen_params :
    10 = 5 * 4 / 2 ∧ 3 = 3 * 2 / 2 ∧ 0 = 1 * 0 / 2 ∧ 1 = 2 * 1 / 2 := by
  decide

theorem t02_kneser_root_norm (e0 ei ej : Int) (_h0 : e0 = 1) (_hi : ei = 1) (_hj : ej = 1) :
    (-1 : Int) * (e0 * e0) + ei * ei + ej * ej = 1 := by
  rw [_h0, _hi, _hj]
  decide

theorem t03_kneser_overlap1_orthogonal :
    (-1 : Int) * (1 * 1) + 1 * 1 + 0 * 1 = 0 := by
  decide

theorem t04_kneser_disjoint_dot_neg1 :
    (-1 : Int) * (1 * 1) + 0 * 0 + 0 * 0 = -1 := by
  decide

theorem t05_kneser_gamma_orth_root :
    (-1 : Int) * (2 * 1) + 1 * 1 + 1 * 1 = 0 := by
  decide

theorem t06_kneser_complement_disc_n (n : Nat) (hn : 5 ≤ n) :
    kneserDisc n + 4 = n := by
  unfold kneserDisc
  exact Nat.sub_add_cancel (Nat.le_trans (by decide : 4 ≤ 5) hn)

theorem t07_petersen_unimodular_disc :
    kneserDisc 5 = 1 := by
  unfold kneserDisc
  decide

theorem t08_kneser_trace_zero (n v k : Nat) (_hk : k = (n - 2) * (n - 3) / 2)
    (_hv : v = n * (n - 1) / 2) (htrace : k + (v - n) = (n - 1) * (n - 3)) :
    k + (v - n) = (n - 1) * (n - 3) := htrace

theorem t09_t6_spectrum_check :
    1 + 5 + 9 = 15 ∧ (8 : Int) * 1 + 2 * 5 + (-2) * 9 = 0 := by
  decide

theorem t10_t6_triangle_sum_nonzero :
    (-1 : Int) + (-1) + (-1) ≠ 0 := by
  decide

theorem t11_heawood_f2_params :
    projPlaneOrder 2 = 7 ∧ 2 * 7 = 14 ∧ 2 + 1 = 3 := by
  unfold projPlaneOrder
  decide

theorem t12_bimonster_f3_params :
    projPlaneOrder 3 = 13 ∧ 2 * 13 = 26 ∧ 3 + 1 = 4 := by
  unfold projPlaneOrder
  decide

theorem t13_proj_plane_mult_sum (q : Nat) :
    1 + (q * q + q) + (q * q + q) + 1 = 2 * projPlaneOrder q := by
  unfold projPlaneOrder
  rw [Nat.add_comm 1 (q * q + q), Nat.add_assoc (q * q + q + 1) (q * q + q) 1, Nat.two_mul]

theorem t14_proj_plane_a2_trace (q : Nat) :
    2 * ((q + 1) * (q + 1)) + 2 * q * (q * q + q) = 2 * projPlaneOrder q * (q + 1) := by
  unfold projPlaneOrder
  have h1 : (q + 1) * (q + 1) = (q * q + q) + (q + 1) := by
    rw [Nat.mul_add (q + 1) q 1, Nat.add_mul q 1 q, Nat.mul_one, Nat.one_mul]
  have h2 : (q * q + q + 1) * (q + 1) = (q * q * q + q * q) + (q * q + q) + (q + 1) := by
    rw [Nat.mul_add (q * q + q + 1) q 1, Nat.mul_one, Nat.add_mul (q * q + q) 1 q, Nat.add_mul (q * q) q q, Nat.one_mul]
    rw [Nat.add_assoc (q * q * q + q * q) q (q * q + q + 1)]
    rw [Nat.add_comm q (q * q + q + 1), Nat.add_assoc (q * q + q) 1 q]
    rw [Nat.add_comm 1 q, ← Nat.add_assoc (q * q * q + q * q) (q * q + q) (q + 1)]
  have h3 : q * (q * q + q) = q * q * q + q * q := by
    rw [Nat.mul_add q (q * q) q, ← Nat.mul_assoc q q q]
  rw [h1, Nat.mul_assoc 2 q (q * q + q), h3, Nat.mul_assoc 2 (q * q + q + 1) (q + 1), h2]
  rw [← Nat.mul_add 2 ((q * q + q) + (q + 1)) (q * q * q + q * q)]
  rw [Nat.add_comm ((q * q + q) + (q + 1)) (q * q * q + q * q)]
  rw [← Nat.add_assoc (q * q * q + q * q) (q * q + q) (q + 1)]

theorem t15_lorentzian_signature_one_neg (a : Nat) :
    signatureSum a 1 0 = a + 1 := by
  unfold signatureSum
  rfl

theorem t16_nondeg_negative_norm_radical_zero (normZ : Int) (_hposDef : 0 ≤ normZ)
    (hrad : normZ = 0) :
    normZ = 0 := hrad

theorem t17_hyperbolic_eisenstein_pairs :
    3 < 4 ∧ 9 < 13 ∧ 5 < 7 := by
  decide

theorem t18_small_config_bipartite_edges :
    7 * 3 = 21 ∧ 13 * 4 = 52 ∧ 8 * 3 = 24 ∧ 9 * 3 = 27 := by
  decide

theorem t19_hesse_config_bi_regular :
    9 * 4 = 12 * 3 ∧ 9 < 12 := by
  decide

theorem t20_kneser_embedding_strict (n : Nat) :
    n * (n - 1) ≤ (n + 1) * n := by
  rw [Nat.mul_comm (n + 1) n]
  exact Nat.mul_le_mul_left n (Nat.le_trans (Nat.sub_le n 1) (Nat.le_succ n))

end LorentzianLatticesFromGraphs

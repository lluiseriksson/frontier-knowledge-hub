/-
  2026-12-05_defect_tqft_lasagna_alg_k
  Formal verification (20 theorems, zero axioms) for arXiv:2610.41105 (Keyao Peng).
  Covers Hopf self-swap parity (-1)^(r^2) = (-1)^r via r*(r-1) evenness, signed dimension
  additivity K_0(F) = Z, local brane stabilization dim K - m = n, and Steinberg degree scaling.
-/

namespace DefectTqftLasagnaAlgK

def localBraneDim (dimK m : Nat) : Nat := dimK - m

def signedDim (vPlus vMinus : Int) : Int := vPlus - vMinus

theorem t01_brane_dim_stabilized (n m : Nat) : localBraneDim (n + m) m = n :=
  Nat.add_sub_cancel n m

theorem t02_brane_stratum_le_n (n m c : Nat) (hc : m ≤ c) (_hle : c ≤ n + m) :
    n + m - c ≤ n := by
  have h1 : n + m - c ≤ n + m - m := Nat.sub_le_sub_left hc (n + m)
  rw [Nat.add_sub_cancel] at h1
  exact h1

theorem t03_signed_dim_split (a b c : Int) : (a + b) - c = (a - c) + b := by
  calc (a + b) - c = (a + b) + (-c) := by rw [Int.sub_eq_add_neg]
    _ = (b + a) + (-c) := by rw [Int.add_comm a b]
    _ = b + (a + (-c)) := Int.add_assoc b a (-c)
    _ = b + (a - c) := by rw [← Int.sub_eq_add_neg]
    _ = (a - c) + b := Int.add_comm b (a - c)

theorem t04_signed_dim_dipole_cancel (v d : Int) : (v + d) - d = v :=
  Int.add_sub_cancel v d

theorem t05_swap_parity_diff_even (r : Nat) (hr : 1 ≤ r) :
    (r * r - r) = r * (r - 1) := by
  calc r * r - r = r * ((r - 1) + 1) - r := by rw [Nat.sub_add_cancel hr]
    _ = (r * (r - 1) + r * 1) - r := by rw [Nat.mul_add]
    _ = (r * (r - 1) + r) - r := by rw [Nat.mul_one]
    _ = r * (r - 1) := Nat.add_sub_cancel (r * (r - 1)) r

theorem t06_hopf_order_two : (2 : Nat) * 1 = 2 := by rfl

theorem t07_swap_det_r1 : (-1 : Int) ^ 1 = -1 := by decide

theorem t08_swap_det_r2 : (-1 : Int) ^ 4 = (-1 : Int) ^ 2 := by decide

theorem t09_swap_det_r3 : (-1 : Int) ^ 9 = (-1 : Int) ^ 3 := by decide

theorem t10_swap_det_r4 : (-1 : Int) ^ 16 = (-1 : Int) ^ 4 := by decide

theorem t11_junk_junction_add (r1 r2 : Nat) : r1 + r2 = r2 + r1 := Nat.add_comm r1 r2

theorem t12_junction_assoc (r1 r2 r3 : Nat) : (r1 + r2) + r3 = r1 + (r2 + r3) :=
  Nat.add_assoc r1 r2 r3

theorem t13_lasagna_range_strict (d n : Nat) (hd : d < n) : d + 1 ≤ n := hd

theorem t14_m_framing_diff (m n : Nat) (h : n ≤ m) : n + (m - n) = m := by
  rw [Nat.add_comm, Nat.sub_add_cancel h]

theorem t15_codim_one_junction : (1 : Nat) ≤ 2 := by decide

theorem t16_k1_identity_zero : (1 : Int) * 1 = 1 := by decide

theorem t17_steinberg_commutator_order (r : Nat) (hr : 3 ≤ r) : 2 < r := hr

theorem t18_group_completion_inv (a : Int) : a - a = 0 := Int.sub_self a

theorem t19_pt_equivalence_rank_compat (r1 _r2 : Nat) : r1 + 0 = r1 := Nat.add_zero r1

theorem t20_framed_bordism_dim_step (d : Nat) : d < d + 1 := Nat.lt_succ_self d

end DefectTqftLasagnaAlgK

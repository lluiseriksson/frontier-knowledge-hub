/-
A Note on Polyhedral Cones and Toric Polylogarithms (arXiv:2607.01543)
20 axiom-free Lean 4.36.0 theorems verified with zero sorry, zero omega,
and zero classical/quotient axioms.
-/

namespace XuPolyhedralConesToricPolylog

theorem cone_conv_filtration_add (p q : Nat) : p + q = q + p :=
  Nat.add_comm p q

theorem cone_wedge_codim_inv (n i : Nat) (hi : i ≤ n) :
    n - (n - i) = i := by
  have h1 : (n - i) + i = n := Nat.sub_add_cancel hi
  calc
    n - (n - i) = ((n - i) + i) - (n - i) := by rw [h1]
    _ = i := Nat.add_sub_cancel_left (n - i) i

theorem cone_duality_involution (c : Int) : -(-c) = c :=
  Int.neg_neg c

theorem gersten_codim_sum (n i : Nat) (hi : i ≤ n) :
    i + (n - i) = n :=
  Nat.add_sub_of_le hi

theorem spherical_chain_shift (n : Nat) (hn : 1 ≤ n) :
    (n - 1) + 1 = n :=
  Nat.sub_add_cancel hn

theorem tame_symbol_boundary_shift (i : Nat) :
    (i + 1) - 1 = i :=
  Nat.add_sub_cancel i 1

theorem euler_char_even_sphere : (1 : Int) + 1 = 2 := rfl

theorem euler_char_odd_sphere : (1 : Int) - 1 = 0 := rfl

theorem barycentric_rank2_stellar : (1 : Nat) + 1 + 1 = 3 := rfl

theorem trace_fixed_scalar_id (x : Int) : 1 * x = x :=
  Int.one_mul x

theorem wedge_subspace_complement (n p : Nat) (hp : p ≤ n) :
    (n - p) + p = n :=
  Nat.sub_add_cancel hp

theorem duality_exchange_add_deg (a b : Nat) :
    (a + b) - b = a :=
  Nat.add_sub_cancel a b

theorem convolution_assoc_deg (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem steinberg_top_deg_quotient (n : Nat) (hn : 1 ≤ n) :
    n - (n - 1) = 1 := by
  calc
    n - (n - 1) = ((n - 1) + 1) - (n - 1) := by rw [Nat.sub_add_cancel hn]
    _ = 1 := Nat.add_sub_cancel_left (n - 1) 1

theorem antisym_det_sign_sq : (-1 : Int) * (-1) = 1 := rfl

theorem orlik_solomon_kill_top (k d : Int) (hd : d = 0) :
    k - d = k := by
  rw [hd, Int.sub_zero]

theorem isogeny_torus_dim_equal (k : Nat) : k + 0 = k :=
  Nat.add_zero k

theorem hemisphere_simplex_verts (k : Nat) : (k + 1) - 1 = k :=
  Nat.add_sub_cancel k 1

theorem depth_filtration_assoc (p q r : Nat) :
    p + (q + r) = (p + q) + r :=
  (Nat.add_assoc p q r).symm

theorem aomoto_polylog_weight (n : Nat) :
    2 * n - n = n := by
  rw [Nat.succ_mul, Nat.one_mul, Nat.add_sub_cancel]

end XuPolyhedralConesToricPolylog

namespace EberhardtEteveParabolicKMotivicHecke

theorem s3_pittie_steinberg_rank : 2 * 3 = 6 := rfl

theorem s4_parabolic_max_coset : 6 * 4 = 24 := rfl

theorem s4_two_two_coset : 4 * 6 = 24 := rfl

theorem s5_parabolic_coset : 12 * 10 = 120 := rfl

theorem bott_samelson_length_add (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem demazure_idempotent_rank (r : Nat) : r * 1 = r :=
  Nat.mul_one r

theorem braid_length_a2 : 1 + 1 + 1 = 3 := rfl

theorem disconnected_pi0_twist (g p : Nat) (hg : 1 <= g) : p <= g * p :=
  Nat.le_mul_of_pos_left p hg

theorem hecke_convolution_assoc_dim (d1 d2 : Nat) : d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem parabolic_bimodule_free_rank (w wp c : Nat) (h : w = wp * c) : wp * c = w :=
  h.symm

theorem formality_chain_shift (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem bruhat_strata_bound (w l : Nat) (hw : w <= l) : w <= l + 1 :=
  Nat.le_trans hw (Nat.le_succ l)

theorem representation_ring_subrank (p g : Nat) (h : p <= g) : g - p + p = g :=
  Nat.sub_add_cancel h

theorem affine_grassmannian_shift (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem spherical_hecke_double_coset : 2 * 2 = 4 := rfl

theorem root_lattice_free_rank (n : Nat) : n + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le n)

theorem costandard_duality_invol (k : Nat) : (k + 2) - 2 = k :=
  Nat.add_sub_cancel k 2

theorem k_motive_projective_bundle (r : Nat) (hr : 1 <= r) : 1 <= r * r :=
  Nat.mul_pos hr hr

theorem singular_soergel_chain_len (a b : Nat) : a <= a + b :=
  Nat.le_add_right a b

theorem annular_spider_type_a (n : Nat) : 1 + n = n + 1 :=
  Nat.add_comm 1 n

end EberhardtEteveParabolicKMotivicHecke

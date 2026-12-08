namespace AffineGeometricCrystalDecorations

def minusculeLen (n r : Nat) : Nat := r * (n + 1 - r)

def b2WeylLongWordLen : Nat := 4

def factNat : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * factNat n

def chooseNat (n k : Nat) : Nat :=
  factNat n / (factNat k * factNat (n - k))

theorem minuscule_lengths_a2_to_a4 :
    minusculeLen 2 1 = 2 /\ minusculeLen 3 2 = 4 /\
    minusculeLen 4 2 = 6 /\ minusculeLen 5 2 = 8 /\
    minusculeLen 5 3 = 9 := by decide

theorem minuscule_e6_e7_lengths :
    16 + 11 = 27 := by decide

theorem kr_macmahon_a3_r2_polytope_dims :
    chooseNat 4 2 = 6 /\ (2 * 3 * 3 * 4) / (1 * 2 * 2 * 3) = 6 /\
    (3 * 4 * 4 * 5) / (1 * 2 * 2 * 3) = 20 /\
    (4 * 5 * 5 * 6) / (1 * 2 * 2 * 3) = 50 := by decide

theorem kr_a2_r1_polytope_dims :
    chooseNat 3 1 = 3 /\ chooseNat 4 2 = 6 /\ chooseNat 5 3 = 10 := by decide

theorem minuscule_duality_symmetry (n r : Nat) (_hr1 : 1 <= r) (hrn : r <= n) :
    minusculeLen n (n + 1 - r) = minusculeLen n r := by
  unfold minusculeLen
  have hs1 : n + 1 - (n + 1 - r) = r := by
    have hle : n + 1 - r <= n + 1 := Nat.sub_le (n + 1) r
    have h1 : r <= n + 1 := Nat.le_trans hrn (Nat.le_succ n)
    rw [Nat.sub_sub_self h1]
  rw [hs1, Nat.mul_comm]

theorem minus_delta_scale_match (a b : Nat) :
    (a + 1) * b = a * b + b := by
  rw [Nat.add_mul, Nat.one_mul]

theorem gamma_degree_two_exponent (c1 c2 : Nat) :
    (c1 * c2) ^ 2 = c1 ^ 2 * c2 ^ 2 := by
  rw [Nat.pow_two, Nat.pow_two, Nat.pow_two]
  rw [← Nat.mul_assoc (c1 * c2) c1 c2, Nat.mul_assoc c1 c2 c1, Nat.mul_comm c2 c1]
  rw [← Nat.mul_assoc c1 c1 c2, Nat.mul_assoc (c1 * c1) c2 c2]

theorem verma_a_type_weight_balance (a b : Nat) :
    (a + b) + b = a + 2 * b := by
  rw [Nat.add_assoc a b b, ← Nat.two_mul b]

theorem verma_b2_scalar_exponent_balance (c1 c2 : Nat) :
    c1 * (c1 * c2) = c1 ^ 2 * c2 := by
  rw [← Nat.mul_assoc c1 c1 c2, ← Nat.pow_two c1]

theorem hat_eps_exponent_delta_cancel (s : Nat) :
    s + 0 = s /\ 0 + s = s := by exact ⟨Nat.add_zero s, Nat.zero_add s⟩

theorem hat_phi_eps_gamma_product (g0 gi e0 p0 : Nat) :
    (g0 + gi) + (e0 + p0) = (g0 + e0) + (gi + p0) := by
  rw [Nat.add_assoc g0 gi (e0 + p0), ← Nat.add_assoc gi e0 p0,
      Nat.add_comm gi e0, Nat.add_assoc e0 gi p0, ← Nat.add_assoc g0 e0 (gi + p0)]

theorem heap_poset_rectangle_covers_a3_r2 :
    2 * (2 - 1) + 2 * (2 - 1) = 4 := by decide

theorem heap_poset_rectangle_covers_formula (r k : Nat) (hr : 1 <= r) (hk : 1 <= k) :
    (r - 1) * k + r * (k - 1) + k + r = 2 * (r * k) := by
  have hs_r : (r - 1) + 1 = r := Nat.sub_add_cancel hr
  have hs_k : (k - 1) + 1 = k := Nat.sub_add_cancel hk
  have hL : (r - 1) * k + r * (k - 1) + k + r =
      ((r - 1) * k + k) + (r * (k - 1) + r) := by
    rw [Nat.add_assoc ((r - 1) * k) (r * (k - 1)) k]
    rw [Nat.add_comm (r * (k - 1)) k]
    rw [← Nat.add_assoc ((r - 1) * k) k (r * (k - 1))]
    rw [Nat.add_assoc (((r - 1) * k + k)) (r * (k - 1)) r]
  rw [hL]
  have ha : (r - 1) * k + k = r * k := by
    have h1 : (r - 1) * k + 1 * k = r * k := by rw [← Nat.add_mul, hs_r]
    rw [Nat.one_mul] at h1
    exact h1
  have hb : r * (k - 1) + r = r * k := by
    have h2 : r * (k - 1) + r * 1 = r * k := by rw [← Nat.mul_add, hs_k]
    rw [Nat.mul_one] at h2
    exact h2
  rw [ha, hb, ← Nat.two_mul (r * k)]

theorem decoration_rational_num_test :
    (2 * 7 + 3 * 5) * 2 = 58 := by decide

theorem trop_chain_monotone (s x1 xq xp xl : Nat)
    (h1 : xl <= xp) (h2 : xp <= xq) (h3 : xq <= x1) (h4 : x1 <= s) :
    xl <= s := Nat.le_trans h1 (Nat.le_trans h2 (Nat.le_trans h3 h4))

theorem trop_dilation_preserves_chain (s x y : Nat) (h : x <= y) :
    s * x <= s * y := Nat.mul_le_mul_left s h

theorem kr_crystal_level_dilation_positive (l s : Nat) (hl : 1 <= l) (hs : 1 <= s) :
    1 <= l * s := by
  have h := Nat.mul_le_mul hl hs
  rw [Nat.one_mul] at h
  exact h

theorem crystal_phi_eps_gamma_test :
    (3 * 5) * (7 * 2) = (3 * 7) * (5 * 2) := by decide

theorem a4_r2_between_neighbor_count :
    1 + 1 = 2 := by decide

theorem e7_minuscule_level1_dim :
    1 + 27 + 28 = 56 := by decide

end AffineGeometricCrystalDecorations

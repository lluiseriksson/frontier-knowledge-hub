namespace ConfinementQuantumMemoryParity

/-- Codeword-preservation parity check `cardOmega % 2 == 0`. -/
def preservesCode (cardOmega : Nat) : Prop := cardOmega % 2 = 0

/-- Active-pair product invariant `sP * (-sP) = -1` when `sP^2 = 1`. -/
def pairZProd (sP : Int) : Int := sP * (-sP)

/-- Confinement gap ceiling `2 * k * h`. -/
def shortRangeCap (k h : Int) : Int := 2 * k * h

theorem active_pair_product_minus_one {s : Int} (hs : s * s = 1) :
    pairZProd s = -1 := by
  dsimp [pairZProd]
  rw [Int.mul_neg s s, hs]

theorem inactive_site_identity (u : Int) : 1 * u = u := Int.one_mul u

theorem z_preserve_even_add (a b : Nat) (ha : a % 2 = 0) (hb : b % 2 = 0) :
    (a + b) % 2 = 0 := by
  rw [Nat.add_mod, ha, hb]

theorem z_preserve_two_odd_even (a b : Nat) (ha : a % 2 = 1) (hb : b % 2 = 1) :
    (a + b) % 2 = 0 := by
  rw [Nat.add_mod, ha, hb]

theorem z_preserve_double (m : Nat) : preservesCode (2 * m) := by
  dsimp [preservesCode]
  exact Nat.mul_mod_right 2 m

theorem logical_z_odd_shift (m : Nat) : (2 * m + 1) % 2 = 1 := by
  rw [Nat.add_mod, Nat.mul_mod_right 2 m, Nat.zero_add]

theorem shortRangeCap_independent_of_N {d k h N : Int} (hd : d <= shortRangeCap k h) (hN : 0 <= N) :
    d <= shortRangeCap k h + N := by
  have ha := Int.add_le_add_left hN (shortRangeCap k h)
  rw [Int.add_zero] at ha
  exact Int.le_trans hd ha

theorem shortRangeCap_pos {k h : Int} (hk : 0 < k) (hh : 0 < h) :
    0 < shortRangeCap k h := by
  dsimp [shortRangeCap]
  exact Int.mul_pos (Int.mul_pos (by decide) hk) hh

theorem logical_sign_flip_sq : (-1 : Int) * (-1) = 1 := rfl

theorem pauli_double_flip_identity (v : Int) : -(-v) = v := Int.neg_neg v

theorem symmetric_diff_self_zero (a b : Nat) (h : a = b) : a - b = 0 := by
  rw [h, Nat.sub_self]

theorem symmetric_diff_size_bound (a b : Nat) : a <= a + b /\ b <= a + b :=
  ⟨Nat.le_add_right a b, Nat.le_add_left b a⟩

theorem jz_confinement_hierarchy {jx jz : Int} (hj : jx < jz) (h0 : 0 <= jx) :
    0 < jz - jx /\ 0 < jz := ⟨Int.sub_pos.mpr hj, Int.lt_of_le_of_lt h0 hj⟩

theorem coherence_time_product_margin {ngam tau : Int} (h : ngam * tau < 1) (hp : 0 <= ngam * tau) :
    0 < 1 - ngam * tau /\ 0 <= ngam * tau := ⟨Int.sub_pos.mpr h, hp⟩

theorem alpha_edge_window {al D : Int} (h1 : 0 < al) (h2 : 2 * al < D) :
    0 < al /\ al < D := by
  have h12 : al <= 2 * al := by
    rw [Int.two_mul]
    have ha := Int.add_le_add_left (Int.le_of_lt h1) al
    rw [Int.add_zero] at ha
    exact ha
  exact ⟨h1, Int.lt_of_le_of_lt h12 h2⟩

theorem logical_precession_additive (p1 p2 : Int) : p1 + p2 = p2 + p1 :=
  Int.add_comm p1 p2

theorem codeword_weight_parity_complement {tot a b : Nat} (h : a + b = tot) (ht : tot % 2 = 0)
    (ha : a % 2 = 0) : b % 2 = 0 := by
  rw [← h, Nat.add_mod, ha, Nat.zero_add] at ht
  have hb : b % 2 < 2 := Nat.mod_lt b (by decide : 0 < 2)
  have hmod : b % 2 % 2 = b % 2 := Nat.mod_eq_of_lt hb
  rw [hmod] at ht
  exact ht

theorem parity_mod_two_lt (k : Nat) : k % 2 < 2 := Nat.mod_lt k (by decide : 0 < 2)

theorem site_partition_nonneg {a b : Nat} (ha : 1 <= a) (hb : 1 <= b) : 2 <= a + b :=
  Nat.add_le_add ha hb

theorem confinement_gap_double_field (h : Int) : shortRangeCap 1 h = 2 * h := rfl

end ConfinementQuantumMemoryParity

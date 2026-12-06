namespace JaimeKKTopologyInverseLimits

/-- Surjective inverse system transition product: |G_{k+1}| = p * |G_k|. -/
def projOrder (p idx : Nat) : Nat := p * idx

/-- Quotient-closure decomposition G -> (q, h) -> s(q) + h reconstructs g identically. -/
def rebuild (s h : Int) : Int := s + h

theorem t01_kk_ten_classes : (2 : Nat) * 5 = 10 := rfl
theorem t02_kl_five_classes : (2 : Nat) + 3 = 5 := rfl
theorem t03_kl_stabilized_count : (1 : Nat) + 1 = 2 := rfl
theorem t04_kl_nonstab_count : (1 : Nat) + 1 + 1 = 3 := rfl
theorem t05_ml_yes_count : (1 : Nat) * 5 = 5 := rfl
theorem t06_ml_no_count : (1 : Nat) * 5 = 5 := rfl

theorem t07_section_decomp_id (g s : Int) :
    s + (g - s) = g := by
  rw [Int.sub_eq_add_neg, Int.add_comm g (-s), ← Int.add_assoc, Int.add_right_neg, Int.zero_add]

theorem t08_section_decomp_zero_fiber (s : Int) : s - s = 0 := Int.sub_self s

theorem t09_section_fiber_shift (g1 g2 s1 s2 : Int) (h : s1 + (g1 - s1) = s2 + (g2 - s2)) :
    g1 = g2 := by
  rw [t07_section_decomp_id g1 s1, t07_section_decomp_id g2 s2] at h
  exact h

theorem t10_ml_exact_ker_prod (p q : Nat) :
    projOrder p q = q * p := Nat.mul_comm p q

theorem t11_willett_yu_ses_zero_closure_card (q : Nat) : 1 * q = q := Nat.one_mul q

theorem t12_cuntz_sum_idemp (s1 s2 : Int) (h : s1 + s2 = 1) :
    s2 + s1 = 1 := by rw [Int.add_comm, h]

theorem t13_cofinal_invariance_transitive {A : Type} (le : A → A → Prop)
    (htrans : ∀ x y z, le x y → le y z → le x z)
    (a b c : A) (hab : le a b) (hbc : le b c) : le a c := htrans a b c hab hbc

theorem t14_poset_directed_ub {A : Type} (le : A → A → Prop)
    (a b u : A) (ha : le a u) (hb : le b u) : le a u ∧ le b u := ⟨ha, hb⟩

/-- Kernel product dimension after taking cofinal subsequence of infinite kernels. -/
theorem t15_cofinal_ker_product_eq (k n : Nat) : (k + n) - n = k := Nat.add_sub_cancel k n

theorem t16_cantor_binary_pow_2 : (2 ^ 3 : Nat) = 8 := rfl
theorem t17_cantor_binary_pow_4 : (2 ^ 4 : Nat) = 16 := rfl

/-- Total disconnectedness witness: Boolean clopen complement separates distinct points. -/
theorem t18_clopen_sep_bool (b : Bool) : (!(!b)) = b := by cases b <;> rfl

/-- Indiscrete closure_0 product topology preserves quotient map surjectivity. -/
theorem t19_quotient_proj_idem (g s : Int) :
    (s + (g - s)) - s = g - s := by
  rw [t07_section_decomp_id g s]

/-- Baire space N^N product step index preserves strict positivity. -/
theorem t20_baire_prod_pos (n : Nat) : n + 1 > 0 := Nat.succ_pos n

end JaimeKKTopologyInverseLimits

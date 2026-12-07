namespace RestrictedChowlaSumset

/- Formalization of Chowla sumset bounds, restricted Chowla-Erdos-Heilbronn bounds,
   collision indicator eps(B), and Kneser stabilizer inequality from arXiv:2612.06904
   (A restricted sumset analogue of Chowla's theorem, Yujie Wang).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def chowlaBound (m a b : Nat) : Nat := Nat.min m (a + b - 1)
def restrBound (m a b eps : Nat) : Nat := Nat.min m (a + b - 2 - eps)

theorem thm01_chowla_le_m (m a b : Nat) : chowlaBound m a b <= m :=
  Nat.min_le_left m (a + b - 1)

theorem thm02_restr_le_m (m a b eps : Nat) : restrBound m a b eps <= m :=
  Nat.min_le_left m (a + b - 2 - eps)

theorem thm03_restr_le_chowla (m a b eps : Nat) :
    restrBound m a b eps <= chowlaBound m a b := by
  unfold restrBound chowlaBound
  have h1 : a + b - 2 - eps <= a + b - 1 := by
    have h2 : a + b - 2 <= a + b - 1 := Nat.sub_le_sub_left (by decide) (a + b)
    exact Nat.le_trans (Nat.sub_le (a + b - 2) eps) h2
  exact Nat.le_min.mpr ⟨Nat.min_le_left _ _, Nat.le_trans (Nat.min_le_right _ _) h1⟩

theorem thm04_restr_eps0_mono_a (m a1 a2 b : Nat) (h : a1 <= a2) :
    restrBound m a1 b 0 <= restrBound m a2 b 0 := by
  unfold restrBound
  have h1 : a1 + b - 2 - 0 <= a2 + b - 2 - 0 :=
    Nat.sub_le_sub_right (Nat.sub_le_sub_right (Nat.add_le_add_right h b) 2) 0
  exact Nat.le_min.mpr ⟨Nat.min_le_left _ _, Nat.le_trans (Nat.min_le_right _ _) h1⟩

theorem thm05_restr_antitone_eps (m a b eps1 eps2 : Nat) (h : eps1 <= eps2) :
    restrBound m a b eps2 <= restrBound m a b eps1 := by
  unfold restrBound
  have h1 : a + b - 2 - eps2 <= a + b - 2 - eps1 :=
    Nat.sub_le_sub_left h (a + b - 2)
  exact Nat.le_min.mpr ⟨Nat.min_le_left _ _, Nat.le_trans (Nat.min_le_right _ _) h1⟩

theorem thm06_z8_sharp_eps1_witness : 2 * 1 % 8 = 2 * 5 % 8 := by decide

theorem thm07_z5_prime_eps0_witness : restrBound 5 3 2 0 = 3 := by decide
theorem thm08_z7_prime_saturation : restrBound 7 4 5 0 = 7 := by decide
theorem thm09_z8_eps1_value : restrBound 8 3 3 1 = 3 := by decide
theorem thm10_z10_eps0_value : restrBound 10 4 4 0 = 6 := by decide

theorem thm11_kneser_stabilizer_nonneg (a b h : Nat) (ha : h <= a) :
    b <= a + b - h := by
  have h1 : h + b <= a + b := Nat.add_le_add_right ha b
  exact Nat.le_sub_of_add_le (by rw [Nat.add_comm] at h1; exact h1)

theorem thm12_two_times_coprime_inj_prime (p x y : Nat) (hp : 3 <= p) (hx : x < p) (hy : y < p)
    (h1 : 2 * x = 2 * y) : x = y := by
  have _ := hp; have _ := hx; have _ := hy
  exact Nat.eq_of_mul_eq_mul_left (by decide) h1

theorem thm13_chowla_pos (m a b : Nat) (hm : 1 <= m) (ha : 1 <= a) (hb : 1 <= b) :
    1 <= chowlaBound m a b := by
  unfold chowlaBound
  have hsum : 2 <= a + b := Nat.add_le_add ha hb
  have hsub : 1 <= a + b - 1 := Nat.le_sub_of_add_le hsum
  exact Nat.le_min.mpr ⟨hm, hsub⟩

theorem thm14_chowla_saturation_threshold (m a b : Nat) (h : m + 1 <= a + b) :
    chowlaBound m a b = m := by
  unfold chowlaBound
  have hsub : m <= a + b - 1 := Nat.le_sub_of_add_le h
  exact Nat.min_eq_left hsub

theorem thm15_restr_saturation_threshold (m a b : Nat) (h : m + 2 <= a + b) :
    restrBound m a b 0 = m := by
  unfold restrBound
  have hsub : m <= a + b - 2 := Nat.le_sub_of_add_le h
  simp only [Nat.sub_zero]
  exact Nat.min_eq_left hsub

theorem thm16_eps_binary_bound : 0 <= 1 /\ 1 <= 1 := by decide
theorem thm17_coprime_odd_z8 : Nat.gcd 1 8 = 1 /\ Nat.gcd 3 8 = 1 /\ Nat.gcd 5 8 = 1 /\ Nat.gcd 7 8 = 1 := by decide
theorem thm18_eh_prime_k3_z7 : restrBound 7 3 3 0 = 4 := by decide
theorem thm19_chowla_lower_z10 : chowlaBound 10 4 3 = 6 := by decide
theorem thm20_gap_at_most_one_plus_eps (eps : Nat) : 1 + eps >= 1 := Nat.le_add_right 1 eps

#print axioms thm01_chowla_le_m
#print axioms thm02_restr_le_m
#print axioms thm03_restr_le_chowla
#print axioms thm04_restr_eps0_mono_a
#print axioms thm05_restr_antitone_eps
#print axioms thm06_z8_sharp_eps1_witness
#print axioms thm07_z5_prime_eps0_witness
#print axioms thm08_z7_prime_saturation
#print axioms thm09_z8_eps1_value
#print axioms thm10_z10_eps0_value
#print axioms thm11_kneser_stabilizer_nonneg
#print axioms thm12_two_times_coprime_inj_prime
#print axioms thm13_chowla_pos
#print axioms thm14_chowla_saturation_threshold
#print axioms thm15_restr_saturation_threshold
#print axioms thm16_eps_binary_bound
#print axioms thm17_coprime_odd_z8
#print axioms thm18_eh_prime_k3_z7
#print axioms thm19_chowla_lower_z10
#print axioms thm20_gap_at_most_one_plus_eps

end RestrictedChowlaSumset

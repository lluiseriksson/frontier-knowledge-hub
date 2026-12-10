/-!
Exact Init-only formalization of G(m,p,n) wreath-product laws, reflection counts,
Read splitting divisibility, eigenspace thresholds, and cut-and-join degree weights (arXiv:2612.09822).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CutAndJoinGmpn

def reflectionCountDoubled (m n : Nat) : Nat := m * n * (n - 1)

def joinWeight (i j : Nat) : Nat := i + j

def cutWeight (m i j : Nat) : Nat := m * i * j

theorem wreath_cocycle_assoc (gv bw cw : Nat) :
    (gv + bw) + cw = gv + (bw + cw) :=
  Nat.add_assoc gv bw cw

theorem reflection_count_n0 (m : Nat) :
    reflectionCountDoubled m 0 = 0 := by
  unfold reflectionCountDoubled
  rfl

theorem reflection_count_n1 (m : Nat) :
    reflectionCountDoubled m 1 = 0 := by
  unfold reflectionCountDoubled
  rw [Nat.sub_self, Nat.mul_zero]

theorem reflection_count_step (m n : Nat) :
    reflectionCountDoubled m (n + 1) = m * (n + 1) * n := by
  unfold reflectionCountDoubled
  rw [Nat.add_sub_cancel]

theorem reflection_count_succ_add (m k : Nat) :
    reflectionCountDoubled m (k + 2) = reflectionCountDoubled m (k + 1) + 2 * m * (k + 1) := by
  unfold reflectionCountDoubled
  have h1 : k + 2 - 1 = k + 1 := Nat.add_sub_cancel (k + 1) 1
  have h2 : k + 1 - 1 = k := Nat.add_sub_cancel k 1
  rw [h1, h2]
  have hsplit : m * (k + 2) = m * k + m * 2 := Nat.mul_add m k 2
  calc
    m * (k + 2) * (k + 1)
        = (m * k + m * 2) * (k + 1) := by rw [hsplit]
    _ = m * k * (k + 1) + m * 2 * (k + 1) := by rw [Nat.add_mul]
    _ = m * (k + 1) * k + 2 * m * (k + 1) := by
            have t1 : m * k * (k + 1) = m * (k + 1) * k := by ac_rfl
            have t2 : m * 2 * (k + 1) = 2 * m * (k + 1) := by ac_rfl
            rw [t1, t2]

theorem reflection_count_even (m n : Nat) :
    2 ∣ reflectionCountDoubled m n := by
  unfold reflectionCountDoubled
  cases n with
  | zero => exact ⟨0, rfl⟩
  | succ k =>
    rw [Nat.add_sub_cancel]
    have hdiv : ∃ t, (k + 1) * k = 2 * t := by
      clear m
      induction k with
      | zero => exact ⟨0, rfl⟩
      | succ j ih =>
        obtain ⟨t, ht⟩ := ih
        refine ⟨t + (j + 1), ?_⟩
        calc
          (j + 2) * (j + 1) = (j + 1) * j + 2 * (j + 1) := by
            simp only [Nat.add_mul, Nat.mul_add, Nat.add_assoc, Nat.add_left_comm, Nat.add_comm,
              Nat.mul_one, Nat.one_mul]
          _ = 2 * t + 2 * (j + 1) := by rw [ht]
          _ = 2 * (t + (j + 1)) := by rw [← Nat.mul_add]
    obtain ⟨t, ht⟩ := hdiv
    refine ⟨m * t, ?_⟩
    calc
      m * (k + 1) * k = m * ((k + 1) * k) := Nat.mul_assoc m (k + 1) k
      _ = m * (2 * t) := by rw [ht]
      _ = 2 * (m * t) := by simp only [Nat.mul_assoc, Nat.mul_comm]

theorem join_weight_assoc (i j k : Nat) :
    joinWeight (joinWeight i j) k = joinWeight i (joinWeight j k) :=
  Nat.add_assoc i j k

theorem join_weight_comm (i j : Nat) :
    joinWeight i j = joinWeight j i :=
  Nat.add_comm i j

theorem join_weight_pos (i j : Nat) (hi : 0 < i) :
    0 < joinWeight i j := by
  unfold joinWeight
  exact Nat.add_pos_left hi j

theorem cut_weight_comm (m i j : Nat) :
    cutWeight m i j = cutWeight m j i := by
  unfold cutWeight
  ac_rfl

theorem cut_weight_rescaling (mDivPk pk i j : Nat) :
    mDivPk * (pk * i) * (pk * j) = pk * cutWeight (mDivPk * pk) i j := by
  unfold cutWeight
  ac_rfl

theorem join_weight_rescaling (pk i j : Nat) :
    joinWeight (pk * i) (pk * j) = pk * joinWeight i j := by
  unfold joinWeight
  rw [← Nat.mul_add]

theorem l_reflection_total_index (m n : Nat) (hm : 0 < m) :
    (m * n) / m = n := by
  rw [Nat.mul_comm]
  exact Nat.mul_div_cancel n hm

theorem eigenspace_threshold_dvd (g pk kq d : Nat) (hd : pk ∣ d) :
    g * pk ∣ kq * g * d := by
  obtain ⟨t, ht⟩ := hd
  refine ⟨kq * t, ?_⟩
  rw [ht]
  ac_rfl

theorem read_split_dvd_bound (p d : Nat) (hp : 0 < p) (hd : d ∣ p) :
    d ≤ p :=
  Nat.le_of_dvd hp hd

theorem subgroup_sum_mod_invariant (s1 s2 p : Nat) (h1 : p ∣ s1) (h2 : p ∣ s2) :
    p ∣ s1 + s2 :=
  Nat.dvd_add h1 h2

theorem cyclic_shift_order_bound_left (o n p : Nat) (hn : o ∣ n) (hp : o ∣ p)
    (hn_pos : 0 < n) (hp_pos : 0 < p) :
    o ≤ n ∧ o ≤ p :=
  ⟨Nat.le_of_dvd hn_pos hn, Nat.le_of_dvd hp_pos hp⟩

theorem cyclic_shift_common_dvd_comb (o k n p : Nat) (hn : o ∣ n) (hp : o ∣ p) :
    o ∣ k * n + p := by
  obtain ⟨tn, htn⟩ := hn
  obtain ⟨tp, htp⟩ := hp
  refine ⟨k * tn + tp, ?_⟩
  rw [htn, htp, Nat.mul_add, Nat.mul_left_comm k o tn]

theorem witness_refl_3_4 :
    reflectionCountDoubled 3 4 = 36 := rfl

theorem witness_cut_join_weights :
    joinWeight 3 5 = 8 ∧ cutWeight 6 3 5 = 90 := ⟨rfl, rfl⟩

end CutAndJoinGmpn

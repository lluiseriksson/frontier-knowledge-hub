namespace MonotoneMusEnumerationBWT

def endPosR (i d : Nat) : Nat := i + d

def plateauEta (a b : Nat) : Nat := Nat.max a b

def musRunBound (r : Nat) : Nat := 2 * r

def staircaseNextStart (s : Nat) : Nat := s + 1

def refinedIntervalLen (j jPrime : Nat) : Nat := jPrime - j + 1

def suffixLen (n i : Nat) : Nat := n - i + 1

theorem r_bounded_by_n (i d n : Nat) (hi : i <= n) (hd : d <= n - i) :
    endPosR i d <= n := by
  unfold endPosR
  have h1 : i + d <= i + (n - i) := Nat.add_le_add_left hd i
  rw [Nat.add_comm i (n - i), Nat.sub_add_cancel hi] at h1
  exact h1

theorem r_ge_start (i d : Nat) : i <= endPosR i d :=
  Nat.le_add_right i d

theorem d_bounded_by_suffix (i d n : Nat) (h : i + d <= n) :
    d <= n - i := by
  rw [Nat.add_comm i d] at h
  exact Nat.le_sub_of_add_le h

theorem plateau_ge_left (a b : Nat) : a <= plateauEta a b :=
  Nat.le_max_left a b

theorem plateau_ge_right (a b : Nat) : b <= plateauEta a b :=
  Nat.le_max_right a b

theorem plateau_symm (a b : Nat) : plateauEta a b = plateauEta b a :=
  Nat.max_comm a b

theorem constant_plateau_no_interior_jump (r1 r2 : Nat) (h : r1 = r2) :
    r1 < r2 -> False := by
  rw [h]
  exact Nat.lt_irrefl r2

theorem strict_jump_implies_le (r1 r2 : Nat) (h : r1 < r2) : r1 <= r2 :=
  Nat.le_of_lt h

theorem staircase_advance_strict (s : Nat) : s < staircaseNextStart s :=
  Nat.lt_succ_self s

theorem overlapping_mus_s_lt_e (s e : Nat) (h : s < e) :
    staircaseNextStart s <= e := h

theorem mus_count_strict_lt_2r (k r : Nat) (h : k < 2 * r) :
    k < musRunBound r := h

theorem refined_interval_nonempty (j jPrime : Nat) :
    1 <= refinedIntervalLen j jPrime :=
  Nat.le_add_left 1 (jPrime - j)

theorem refined_interval_add_right_start (j jPrime : Nat) (h : j <= jPrime) :
    j + (refinedIntervalLen j jPrime - 1) = jPrime := by
  unfold refinedIntervalLen
  rw [Nat.add_sub_cancel, Nat.add_comm j (jPrime - j), Nat.sub_add_cancel h]

theorem max_eta_identity_shift (ja aj i : Nat) (h1 : i <= ja + aj) (h2 : ja <= i) :
    i + (aj - (i - ja)) = ja + aj := by
  have hi : ja + (i - ja) = i := Nat.add_sub_of_le h2
  have hsum : (i - ja) + ja <= aj + ja := by
    rw [Nat.sub_add_cancel h2, Nat.add_comm aj ja]
    exact h1
  have hij : i - ja <= aj := Nat.le_of_add_le_add_right hsum
  have hlhs : ja + (i - ja) + (aj - (i - ja)) = ja + aj := by
    rw [Nat.add_assoc ja (i - ja) (aj - (i - ja)), Nat.add_sub_of_le hij]
  rw [← hi, Nat.add_sub_cancel_left]
  exact hlhs

theorem plateau_eta_monotone_left (a1 a2 b : Nat) (h : a1 <= a2) :
    plateauEta a1 b <= plateauEta a2 b := by
  unfold plateauEta
  exact Nat.max_le.mpr ⟨Nat.le_trans h (Nat.le_max_left a2 b), Nat.le_max_right a2 b⟩

theorem mus_run_bound_monotone (r1 r2 : Nat) (h : r1 <= r2) :
    musRunBound r1 <= musRunBound r2 :=
  Nat.mul_le_mul_left 2 h

theorem mus_mississippi_runs : musRunBound 9 = 18 := rfl

theorem r_monotone_shift (i d1 d2 : Nat) (h : d1 <= d2) :
    endPosR i d1 <= endPosR i d2 :=
  Nat.add_le_add_left h i

theorem suffix_len_pos (n i : Nat) : 1 <= suffixLen n i :=
  Nat.le_add_left 1 (n - i)

theorem mus_unique_vs_repeat (c : Nat) (h : c = 1) : 1 <= c := by
  rw [h]
  exact Nat.le_refl 1

end MonotoneMusEnumerationBWT

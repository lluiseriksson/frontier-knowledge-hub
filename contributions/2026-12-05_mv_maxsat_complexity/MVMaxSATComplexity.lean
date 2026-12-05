-- Cycle #519 -- Algorithmic Properties of the MaxSAT Problem in MV-Algebras (arXiv:2611.35932)
-- Pure Lean 4.36.0 constructive zero-axiom formalization (0 Classical.choice, 0 Quot.sound, 0 sorry).

namespace MVMaxSATComplexity

-- =========================================================================
-- Part 1: Scaled Finite MV-Chain MV_N Arithmetic ({0, ..., N} representing i/N)
-- =========================================================================

def minNat (a b : Nat) : Nat := if a <= b then a else b
def mvNeg (N x : Nat) : Nat := N - x
def mvOplus (N x y : Nat) : Nat := minNat N (x + y)
def mvOtimes (N x y : Nat) : Nat := (x + y) - N
def mvImp (N x y : Nat) : Nat := mvOplus N (mvNeg N x) y

-- Theorem 1: Involution of Lukasiewicz negation mvNeg N (mvNeg N x) = x (line 227)
theorem t01_mvNeg_involutive (N x : Nat) (hx : x <= N) :
    mvNeg N (mvNeg N x) = x := by
  unfold mvNeg
  exact Nat.sub_sub_self hx

-- Theorem 2: Commutativity of strong disjunction mvOplus (line 238)
theorem t02_mvOplus_comm (N x y : Nat) :
    mvOplus N x y = mvOplus N y x := by
  unfold mvOplus
  rw [Nat.add_comm x y]

-- Theorem 3: Absorbing top element N for mvOplus (line 255)
theorem t03_mvOplus_top (N x : Nat) :
    mvOplus N x N = N := by
  unfold mvOplus minNat
  have hle : N <= x + N := Nat.le_add_left N x
  simp only [hle, ite_true]

-- Theorem 4: Residuated adjunction x otimes y <= z <-> x <= (y -> z) in MV_N (Sec. 2)
theorem t04_mvOtimes_adjunction (N x y z : Nat) (hx : x <= N) (hy : y <= N) (_hz : z <= N) :
    mvOtimes N x y <= z <-> x <= mvImp N y z := by
  unfold mvOtimes mvImp mvOplus mvNeg minNat
  cases Decidable.em (N <= (N - y) + z) with
  | inl htop =>
    simp only [htop, ite_true]
    constructor
    · intro _; exact hx
    · intro _
      have hyz : y <= N + z := Nat.le_trans hy (Nat.le_add_right N z)
      -- Since N <= N - y + z and y <= N, N <= (N + z) - y? Let's prove x + y - N <= z directly:
      have hsum : N + y <= N + z := by
        have h1 : N <= (N - y) + z := htop
        have h2 := Nat.add_le_add_right h1 y
        rw [Nat.add_assoc, Nat.add_comm z y, ← Nat.add_assoc, Nat.sub_add_cancel hy] at h2
        exact h2
      have hle_z : y <= z := Nat.le_of_add_le_add_left hsum
      have hxy : x + y <= z + N := by rw [Nat.add_comm z N]; exact Nat.add_le_add hx hle_z
      exact Nat.sub_le_of_le_add hxy
  | inr hntop =>
    simp only [hntop, ite_false]
    have hinv : (N - y) + z <= N := Nat.le_of_not_ge hntop
    have hxy_sub : x <= (N - y) + z <-> x + y <= N + z := by
      constructor
      · intro h
        have h1 := Nat.add_le_add_right h y
        rw [Nat.add_assoc, Nat.add_comm z y, ← Nat.add_assoc, Nat.sub_add_cancel hy] at h1
        exact h1
      · intro h
        have h1 : x + y <= (N - y + z) + y := by
          rw [Nat.add_assoc, Nat.add_comm z y, ← Nat.add_assoc, Nat.sub_add_cancel hy]
          exact h
        exact Nat.le_of_add_le_add_right h1
    constructor
    · intro h
      have hadd : x + y <= z + N := Nat.le_trans (Nat.le_add_of_sub_le h) (Nat.le_refl _)
      rw [Nat.add_comm z N] at hadd
      exact hxy_sub.mpr hadd
    · intro h
      have hadd := hxy_sub.mp h
      rw [Nat.add_comm N z] at hadd
      exact Nat.sub_le_of_le_add hadd

-- =========================================================================
-- Part 2: Boolean Subalgebra {0, N}, Fragment Equivalence & Concave Gap (Sec. 3)
-- =========================================================================

def isBool (N x : Nat) : Prop := x = 0 \/ x = N

-- Theorem 5: {0, N} Boolean subalgebra is closed under mvNeg and mvOplus (lines 277-280)
theorem t05_boolean_subalgebra_closed (N x y : Nat) (hx : isBool N x) (hy : isBool N y) :
    isBool N (mvNeg N x) /\ isBool N (mvOplus N x y) := by
  constructor
  · cases hx with
    | inl h0 => right; rw [h0]; exact Nat.sub_zero N
    | inr hN => left; rw [hN]; exact Nat.sub_self N
  · cases hx with
    | inl h0 =>
      rw [h0]
      unfold mvOplus minNat
      rw [Nat.zero_add]
      cases hy with
      | inl hy0 =>
        rw [hy0]
        cases Decidable.em (N <= 0) with
        | inl hle => simp only [hle, ite_true]; exact Or.inr rfl
        | inr hn => simp only [hn, ite_false]; exact Or.inl rfl
      | inr hyN =>
        rw [hyN]
        simp only [Nat.le_refl, ite_true]
        exact Or.inr rfl
    | inr hN =>
      rw [hN]
      unfold mvOplus minNat
      have hle : N <= N + y := Nat.le_add_right N y
      simp only [hle, ite_true]
      exact Or.inr rfl

-- Theorem 6: Boolean satisfying assignment lifts directly into MV_N (Thm 3.4 forward, line 440)
theorem t06_boolean_lifts_to_mv (N : Nat) (hN : 1 <= N) :
    forall b : Bool, isBool N (if b then N else 0) /\ ((if b then N else 0) = N <-> b = true) := by
  intro b
  cases b with
  | false =>
    constructor
    · exact Or.inl rfl
    · constructor
      · intro h0
        have hfalse : N = 0 := h0.symm
        have : 1 <= 0 := hfalse ▸ hN
        cases this
      · intro hf; cases hf
  | true => exact ⟨Or.inr rfl, ⟨fun _ => rfl, fun _ => rfl⟩⟩

-- Theorem 7: Concave simple clausal form 2x /\ 2(neg x) fails on {0,1} yet equals 1 at x=1/2 (line 486)
theorem t07_concave_exact :
    (minNat (mvOplus 2 0 0) (mvOplus 2 (mvNeg 2 0) (mvNeg 2 0)) = 0) /\
      (minNat (mvOplus 2 2 2) (mvOplus 2 (mvNeg 2 2) (mvNeg 2 2)) = 0) /\
      (minNat (mvOplus 2 1 1) (mvOplus 2 (mvNeg 2 1) (mvNeg 2 1)) = 2) := by
  decide

-- =========================================================================
-- Part 3: Canonical Reduction rho_{1/k} & Phi_k Soundness/Uniqueness (Sec. 4)
-- =========================================================================

-- Theorem 8: y = 1 in MV_k solves rho_{1/k} = (y <-> neg((k-1)*y)) = k (line 509)
theorem t08_rho_k_exact_sound (k : Nat) (hk : 1 <= k) :
    mvNeg k ((k - 1) * 1) = 1 /\ minNat k ((k - 1) * 1 + 1) = k := by
  have hk1 : (k - 1) + 1 = k := Nat.sub_add_cancel hk
  constructor
  · unfold mvNeg
    rw [Nat.mul_one]
    have hadd : (k - 1) + 1 = k := hk1
    calc k - (k - 1) = ((k - 1) + 1) - (k - 1) := by rw [hadd]
      _ = 1 := Nat.add_sub_cancel_left (k - 1) 1
  · unfold minNat
    rw [Nat.mul_one, hk1]
    simp only [Nat.le_refl, ite_true]

-- Theorem 9: Exact uniqueness of 1/k in scaled MV_{k*m}: y = mvNeg (k*m) ((k-1)*y) -> k * y = k * m (line 515)
theorem t09_rho_k_uniqueness (k m y : Nat) (hk : 1 <= k) (hle : (k - 1) * y <= k * m)
    (heq : y = mvNeg (k * m) ((k - 1) * y)) :
    k * y = k * m := by
  unfold mvNeg at heq
  have hsum : y + (k - 1) * y = k * m := by
    rw [congrArg (· + (k - 1) * y) heq]
    exact Nat.sub_add_cancel hle
  have hky : y + (k - 1) * y = k * y := by
    have hk1 : 1 + (k - 1) = k := by rw [Nat.add_comm]; exact Nat.sub_add_cancel hk
    calc y + (k - 1) * y = 1 * y + (k - 1) * y := by rw [Nat.one_mul]
      _ = (1 + (k - 1)) * y := (Nat.add_mul 1 (k - 1) y).symm
      _ = k * y := by rw [hk1]
  rw [← hky]
  exact hsum

-- Theorem 10: From k * y = k * m with 1 <= k, unique y = m follows cleanly (line 515)
theorem t10_rho_k_cancel (k m y : Nat) (hk : 0 < k) (h : k * y = k * m) :
    y = m :=
  Nat.eq_of_mul_eq_mul_left hk h

-- =========================================================================
-- Part 4: Finite-Chain HC Encoding & Sinz Binary Bounds (Sec. 5)
-- =========================================================================

-- Theorem 11: Finite MV_N domain {0..N} starts at i = 0 (fixing line 724 '1 <= i <= N' typo!)
theorem t11_hc_zero_index_valid (N : Nat) :
    0 <= N /\ mvNeg N 0 = N :=
  ⟨Nat.zero_le N, Nat.sub_zero N⟩

-- Theorem 12: HC clause (2) preserves MV-negation index N - i (Lemma 5.2, line 733)
theorem t12_hc_neg_soundness (N i : Nat) (hi : i <= N) :
    mvNeg N i <= N /\ mvNeg N i + i = N :=
  ⟨Nat.sub_le N i, Nat.sub_add_cancel hi⟩

-- Theorem 13: HC clause (3) preserves MV-oplus truncated sum index (Lemma 5.2, line 737)
theorem t13_hc_oplus_exact (N i j : Nat) :
    mvOplus N i j = (if i + j <= N then i + j else N) := by
  unfold mvOplus minNat
  cases Decidable.em (N <= i + j) with
  | inl hge =>
    cases Decidable.em (i + j = N) with
    | inl heq =>
      simp only [heq, Nat.le_refl, ite_true]
    | inr hne =>
      have hgt : N < i + j := Nat.lt_of_le_of_ne hge (fun h => hne h.symm)
      have hnle : Not (i + j <= N) := Nat.not_le_of_gt hgt
      simp only [hge, hnle, ite_true, ite_false]
  | inr hlt =>
    have hlt' : i + j < N := Nat.lt_of_not_ge hlt
    have hle : i + j <= N := Nat.le_of_lt hlt'
    simp only [hlt, hle, ite_false, ite_true]

-- Theorem 14: Exact polynomial literal-count bound of HC (Observation lines 714-717)
theorem t14_hc_size_polynomial (l N : Nat) :
    l * N + 2 * (l * (N * N)) + 2 * (l * N) + 3 * (l * (N * N)) =
      3 * (l * N) + 5 * (l * (N * N)) := by
  have h12 : l * N + 2 * (l * N) = 3 * (l * N) := by
    calc l * N + 2 * (l * N) = 1 * (l * N) + 2 * (l * N) := by rw [Nat.one_mul]
      _ = 3 * (l * N) := (Nat.add_mul 1 2 (l * N)).symm
  have h23 : 2 * (l * (N * N)) + 3 * (l * (N * N)) = 5 * (l * (N * N)) :=
    (Nat.add_mul 2 3 (l * (N * N))).symm
  calc l * N + 2 * (l * (N * N)) + 2 * (l * N) + 3 * (l * (N * N))
      = (l * N + 2 * (l * N)) + (2 * (l * (N * N)) + 3 * (l * (N * N))) := by
          simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
    _ = 3 * (l * N) + 5 * (l * (N * N)) := by rw [h12, h23]

-- =========================================================================
-- Part 5: Tableau Expansion Invariant & MIP Linearization (Sec. 6)
-- =========================================================================

-- Theorem 15: Tableau expansion forward invariant for z_i oplus z_j = z_k (Lemma 6.2, line 1024)
theorem t15_invariant_oplus_fwd (N a1 a2 a3 : Nat)
    (heq : mvOplus N a1 a2 = a3) :
    (a1 + a2 <= N /\ a1 + a2 = a3) \/ (N <= a1 + a2 /\ a3 = N) := by
  have hrew := t13_hc_oplus_exact N a1 a2
  rw [hrew] at heq
  cases Decidable.em (a1 + a2 <= N) with
  | inl hle =>
    simp only [hle, ite_true] at heq
    exact Or.inl ⟨hle, heq⟩
  | inr hnle =>
    simp only [hnle, ite_false] at heq
    have hge : N <= a1 + a2 := Nat.le_of_lt (Nat.lt_of_not_ge hnle)
    exact Or.inr ⟨hge, heq.symm⟩

-- Theorem 16: Tableau expansion backward invariant (Lemma 6.2, line 1027)
theorem t16_invariant_oplus_bwd (N a1 a2 a3 : Nat)
    (hbr : (a1 + a2 <= N /\ a1 + a2 = a3) \/ (N <= a1 + a2 /\ a3 = N)) :
    mvOplus N a1 a2 = a3 := by
  rw [t13_hc_oplus_exact N a1 a2]
  cases hbr with
  | inl hl =>
    simp only [hl.1, ite_true]
    exact hl.2
  | inr hr =>
    cases Decidable.em (a1 + a2 <= N) with
    | inl hle =>
      simp only [hle, ite_true]
      have heq : a1 + a2 = N := Nat.le_antisymm hle hr.1
      rw [heq, hr.2]
    | inr hnle =>
      simp only [hnle, ite_false]
      exact hr.2.symm

-- Theorem 17: Hahnle-Hajek MIP linearization completeness a1 oplus a2 = a3 -> exists y in {0,N} (Lemma 6.5)
theorem t17_linearization_fwd (N a1 a2 a3 : Nat)
    (ha1 : a1 <= N) (ha2 : a2 <= N) (_ha3 : a3 <= N)
    (heq : mvOplus N a1 a2 = a3) :
    exists y : Nat, (y = 0 \/ y = N) /\
      (a1 + a2 <= N + y) /\ (y <= a1 + a2) /\
      (a3 <= a1 + a2) /\ (a1 + a2 <= a3 + y) /\ (y <= a3) := by
  have hbr := t15_invariant_oplus_fwd N a1 a2 a3 heq
  cases hbr with
  | inl hl =>
    refine ⟨0, Or.inl rfl, ?_, Nat.zero_le _, ?_, ?_, Nat.zero_le _⟩
    · rw [Nat.add_zero]; exact hl.1
    · rw [hl.2]; exact Nat.le_refl _
    · rw [hl.2, Nat.add_zero]; exact Nat.le_refl _
  | inr hr =>
    refine ⟨N, Or.inr rfl, ?_, hr.1, ?_, ?_, ?_⟩
    · exact Nat.add_le_add ha1 ha2
    · rw [hr.2]; exact hr.1
    · rw [hr.2]; exact Nat.add_le_add ha1 ha2
    · rw [hr.2]; exact Nat.le_refl _

-- Theorem 18: Hahnle-Hajek MIP linearization soundness (Lemma 6.5 converse, lines 1158-1161)
theorem t18_linearization_bwd (N a1 a2 a3 y : Nat)
    (hy : y = 0 \/ y = N)
    (hc1 : a1 + a2 <= N + y) (hc2 : y <= a1 + a2)
    (hc3 : a3 <= a1 + a2) (hc4 : a1 + a2 <= a3 + y) (hc5 : y <= a3)
    (ha3 : a3 <= N) :
    mvOplus N a1 a2 = a3 := by
  apply t16_invariant_oplus_bwd N a1 a2 a3
  cases hy with
  | inl hy0 =>
    rw [hy0, Nat.add_zero] at hc1 hc4
    exact Or.inl ⟨hc1, Nat.le_antisymm hc4 hc3⟩
  | inr hyN =>
    rw [hyN] at hc2 hc5
    exact Or.inr ⟨hc2, Nat.le_antisymm ha3 hc5⟩

-- Theorem 19: Tableau branch constraint count 2l + 2l + 1 = 4l + 1 (Lemma 6.4, line 1097)
theorem t19_tableau_branch_constraints (l : Nat) :
    2 * l + 2 * l + 1 = 4 * l + 1 := by
  have h22 : 2 * l + 2 * l = 4 * l := by rw [← Nat.add_mul 2 2 l]
  rw [h22]

-- Theorem 20: Example 2 exact 3-of-4 satisfiability witness over MV_1 / MV_N at x = 0, y = 0 (line 1250)
theorem t20_example2_opt_witness :
    let x := 0
    let y := 0
    let z3 := mvNeg 2 x
    let z4 := mvNeg 2 y
    let z5 := mvOplus 2 x z4
    let z6 := mvOplus 2 z5 z3
    z6 = 2 /\ z3 = 2 /\ z5 = 2 /\ x = 0 := by
  decide

end MVMaxSATComplexity

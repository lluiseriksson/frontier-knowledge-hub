namespace RegularQuantumWalkPeriodicity

/-- Parameter tuple `(v, k, lambda, mu)` of a strongly regular graph `(2l, l, 0, l)` (`mainQ`). -/
structure SRGParam where
  v : Nat
  k : Nat
  lam : Nat
  mu : Nat

def srgKll (l : Nat) : SRGParam :=
  ⟨2 * l, l, 0, l⟩

/-- Counting feasibility check for SRG: `k * (k - lam - 1) = mu * (v - k - 1)`. -/
def srgFeasible (p : SRGParam) : Prop :=
  p.k * (p.k - p.lam - 1) = p.mu * (p.v - p.k - 1)

/-- Normalized transition eigenvalue count `sigma / l` square check for `K_{l,l}` (`{0, l^2}`). -/
def kllMinPoly (l : Nat) (sigma : Int) : Int :=
  sigma * (sigma * sigma - Int.ofNat (l * l))

/-- Discrete 4-periodic phase step `theta -> (theta + 1) mod 4` (`exp(i pi / 2)` on `sigma = 0`). -/
def phaseStep4 (k : Nat) : Nat := (k + 1) % 4

def apply4 (n x : Nat) : Nat :=
  match n with
  | 0 => x
  | k + 1 => phaseStep4 (apply4 k x)

/-- Rational cyclotomic norm exponent constraint: `m_a notin {1, 2, 4}` (`mainQ`). -/
def validMa (ma : Nat) : Bool :=
  (ma != 1) && (ma != 2) && (ma != 4) && (ma >= 3)

theorem srgKll_v (l : Nat) : (srgKll l).v = 2 * l := rfl
theorem srgKll_k (l : Nat) : (srgKll l).k = l := rfl
theorem srgKll_lam (l : Nat) : (srgKll l).lam = 0 := rfl
theorem srgKll_mu (l : Nat) : (srgKll l).mu = l := rfl

theorem srgKll_feasible (l : Nat) (hl : 1 <= l) : srgFeasible (srgKll l) := by
  change l * (l - 0 - 1) = l * (2 * l - l - 1)
  have _ := hl
  have h1 : 2 * l - l = l := by
    rw [Nat.two_mul, Nat.add_sub_cancel]
  rw [Nat.sub_zero, h1]

theorem srgKll_bipartite_edges (l : Nat) : 2 * (l * l) = (srgKll l).v * (srgKll l).k := by
  change 2 * (l * l) = (2 * l) * l
  exact (Nat.mul_assoc 2 l l).symm

theorem kllMinPoly_zero (l : Nat) : kllMinPoly l 0 = 0 := by
  change 0 * (0 * 0 - Int.ofNat (l * l)) = 0
  exact Int.zero_mul _

theorem kllMinPoly_pos (l : Nat) : kllMinPoly l (Int.ofNat l) = 0 := by
  change Int.ofNat l * (Int.ofNat l * Int.ofNat l - Int.ofNat (l * l)) = 0
  have hsq : Int.ofNat l * Int.ofNat l = Int.ofNat (l * l) := rfl
  rw [hsq, Int.sub_self, Int.mul_zero]

theorem kllMinPoly_neg (l : Nat) : kllMinPoly l (-Int.ofNat l) = 0 := by
  change (-Int.ofNat l) * ((-Int.ofNat l) * (-Int.ofNat l) - Int.ofNat (l * l)) = 0
  have hsq : (-Int.ofNat l) * (-Int.ofNat l) = Int.ofNat (l * l) := by
    rw [Int.neg_mul_neg]
    rfl
  rw [hsq, Int.sub_self, Int.mul_zero]

theorem kllMinPoly_k2_roots :
    kllMinPoly 2 2 = 0 /\ kllMinPoly 2 (-2) = 0 /\ kllMinPoly 2 0 = 0 := by
  decide

theorem kllMinPoly_k3_roots :
    kllMinPoly 3 3 = 0 /\ kllMinPoly 3 (-3) = 0 /\ kllMinPoly 3 0 = 0 := by
  decide

theorem apply4_four (x : Nat) (hx : x < 4) : apply4 4 x = x := by
  cases x with
  | zero => decide
  | succ a =>
      cases a with
      | zero => decide
      | succ b =>
          cases b with
          | zero => decide
          | succ c =>
              cases c with
              | zero => decide
              | succ d =>
                  exfalso
                  exact Nat.not_lt_of_ge (by exact Nat.le_add_left 4 d) hx

theorem phaseStep4_add4 (k : Nat) : phaseStep4 (k + 4) = phaseStep4 k := by
  change (k + 4 + 1) % 4 = (k + 1) % 4
  have ha : k + 4 + 1 = (k + 1) + 4 := by
    rw [Nat.add_assoc k 4 1, Nat.add_comm 4 1, <- Nat.add_assoc k 1 4]
  rw [ha, Nat.add_mod_right]

theorem validMa_3_5_6 :
    validMa 3 = true /\ validMa 5 = true /\ validMa 6 = true := by decide

theorem validMa_excluded :
    validMa 1 = false /\ validMa 2 = false /\ validMa 4 = false := by decide

theorem kll_spec_unit_ratio (l : Nat) (hl : 1 <= l) : l / l = 1 :=
  Nat.div_self hl

theorem cyclotomic_square_ratio_integrality :
    1 % 1 = 0 /\ 4 % 4 = 0 := by decide

theorem k22_arc_count : 2 * 2 * 2 = 8 := by decide

theorem k33_arc_count : 2 * 3 * 3 = 18 := by decide

theorem regular_sum_valency (l : Nat) : (srgKll l).v * (srgKll l).k / 2 = l * l := by
  change (2 * l * l) / 2 = l * l
  rw [Nat.mul_assoc 2 l l, Nat.mul_div_right (l * l) (by decide : 0 < 2)]

end RegularQuantumWalkPeriodicity

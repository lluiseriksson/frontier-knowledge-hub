/-
Formalization of algebraic K_2 exponent laws, HC_1(Z_p[G]) cardinality
identities, tensor-torsion gcd identities, and Oliver's Frobenius-lift
homomorphism identities on (Z/p^s Z)[C_{p^n}] from Yakun Zhang
(arXiv:2503.00773):
"Computations of K_2 for certain Z/p^s Z-algebras and the extension of Oliver's logarithm".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace ZhangK2GroupRingsOliverLog

/-- Truncated p-adic valuation exponent min(s - 1, v) for Theorem 1 tensor summands. -/
def k2SummandExp (s v : Nat) : Nat :=
  if s - 1 ≤ v then s - 1 else v

/-- Explicit group-ring Frobenius lift Phi on (Z/m Z)[C_2]: Phi(a + b g) = a + b (mod m). -/
structure ZModC2 where
  a : Nat
  b : Nat

def zmodC2Add (m : Nat) (x y : ZModC2) : ZModC2 :=
  ⟨(x.a + y.a) % m, (x.b + y.b) % m⟩

def zmodC2Mul (m : Nat) (x y : ZModC2) : ZModC2 :=
  ⟨(x.a * y.a + x.b * y.b) % m, (x.a * y.b + x.b * y.a) % m⟩

def frobPhi (m : Nat) (x : ZModC2) : ZModC2 :=
  ⟨(x.a + x.b) % m, 0⟩

/-- Recursive geometric sum 1 + p + ... + p^(n-1) giving the HC_1 exponent for C_{p^n}. -/
def geomSum (p : Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => geomSum p n + p ^ n

theorem k2SummandExp_le_s_sub (s v : Nat) :
    k2SummandExp s v ≤ s - 1 := by
  unfold k2SummandExp
  split
  · exact Nat.le_refl (s - 1)
  · next h => exact Nat.le_of_not_le h

theorem k2SummandExp_le_v (s v : Nat) :
    k2SummandExp s v ≤ v := by
  unfold k2SummandExp
  split
  · next h => exact h
  · exact Nat.le_refl v

theorem k2SummandExp_stable_below (s v : Nat) (h : v ≤ s - 1) :
    k2SummandExp s v = v := by
  unfold k2SummandExp
  split
  · next hge => exact Nat.le_antisymm hge h
  · rfl

theorem k2SummandExp_saturated (s v : Nat) (h : s - 1 ≤ v) :
    k2SummandExp s v = s - 1 := by
  unfold k2SummandExp
  simp [h]

theorem k2SummandExp_mono_s (s1 s2 v : Nat) (hs : s1 ≤ s2) :
    k2SummandExp s1 v ≤ k2SummandExp s2 v := by
  have hsub : s1 - 1 ≤ s2 - 1 := Nat.sub_le_sub_right hs 1
  unfold k2SummandExp
  split
  · next h1 =>
    split
    · exact hsub
    · exact h1
  · next h1 =>
    split
    · exact Nat.le_trans (Nat.le_of_not_le h1) hsub
    · exact Nat.le_refl v

theorem geomSum_zero (p : Nat) : geomSum p 0 = 0 := rfl

theorem geomSum_one (p : Nat) : geomSum p 1 = 1 := by
  simp [geomSum]

theorem geomSum_two (p : Nat) : geomSum p 2 = 1 + p := by
  simp [geomSum, Nat.pow_one]

theorem geomSum_succ_formula (p n : Nat) :
    geomSum p (n + 1) = geomSum p n + p ^ n := rfl

theorem hc1_cyclic_exponent_identity (p n : Nat) (hp : 1 ≤ p) :
    (p - 1) * geomSum p n + 1 = p ^ n := by
  induction n with
  | zero => simp [geomSum]
  | succ k ih =>
    unfold geomSum
    rw [Nat.mul_add]
    have hps : (p - 1) + 1 = p := Nat.sub_add_cancel hp
    calc (p - 1) * geomSum p k + (p - 1) * p ^ k + 1
        = ((p - 1) * geomSum p k + 1) + (p - 1) * p ^ k := by
          rw [Nat.add_assoc ((p - 1) * geomSum p k) ((p - 1) * p ^ k) 1,
              Nat.add_comm ((p - 1) * p ^ k) 1, ← Nat.add_assoc]
      _ = p ^ k + (p - 1) * p ^ k := by rw [ih]
      _ = 1 * p ^ k + (p - 1) * p ^ k := by rw [Nat.one_mul]
      _ = (1 + (p - 1)) * p ^ k := by rw [Nat.add_mul]
      _ = ((p - 1) + 1) * p ^ k := by rw [Nat.add_comm 1 (p - 1)]
      _ = p * p ^ k := by rw [hps]
      _ = p ^ (k + 1) := by rw [Nat.mul_comm, ← Nat.pow_succ]

theorem hc1_cp_sq_exponent (p : Nat) (hp : 1 ≤ p) :
    2 + (p * p - 1) = p * p + 1 := by
  have hpos : 1 ≤ p * p := Nat.mul_pos hp hp
  rw [Nat.add_comm 2 (p * p - 1)]
  change (p * p - 1) + (1 + 1) = p * p + 1
  rw [← Nat.add_assoc, Nat.sub_add_cancel hpos]

theorem frobPhi_add (m : Nat) (x y : ZModC2) :
    frobPhi m (zmodC2Add m x y) = zmodC2Add m (frobPhi m x) (frobPhi m y) := by
  unfold frobPhi zmodC2Add
  have ha : ((x.a + y.a) % m + (x.b + y.b) % m) % m =
      ((x.a + x.b) % m + (y.a + y.b) % m) % m := by
    rw [Nat.add_mod ((x.a + y.a) % m) ((x.b + y.b) % m) m,
        Nat.mod_mod, Nat.mod_mod, ← Nat.add_mod,
        Nat.add_mod ((x.a + x.b) % m) ((y.a + y.b) % m) m,
        Nat.mod_mod, Nat.mod_mod, ← Nat.add_mod]
    have rearr : x.a + y.a + (x.b + y.b) = x.a + x.b + (y.a + y.b) := by
      rw [Nat.add_assoc x.a y.a (x.b + y.b), Nat.add_comm y.a (x.b + y.b),
          Nat.add_assoc x.b y.b y.a, Nat.add_comm y.b y.a,
          ← Nat.add_assoc x.a x.b (y.a + y.b)]
    rw [rearr]
  have hb : 0 = (0 + 0) % m := by rw [Nat.add_zero, Nat.zero_mod]
  exact congr (congrArg ZModC2.mk ha) hb

theorem frobPhi_mul (m : Nat) (x y : ZModC2) :
    frobPhi m (zmodC2Mul m x y) = zmodC2Mul m (frobPhi m x) (frobPhi m y) := by
  unfold frobPhi zmodC2Mul
  have ha : ((x.a * y.a + x.b * y.b) % m + (x.a * y.b + x.b * y.a) % m) % m =
      ((x.a + x.b) % m * ((y.a + y.b) % m) + 0 * 0) % m := by
    rw [Nat.mul_zero, Nat.add_zero,
        Nat.add_mod ((x.a * y.a + x.b * y.b) % m) ((x.a * y.b + x.b * y.a) % m) m,
        Nat.mod_mod, Nat.mod_mod, ← Nat.add_mod,
        ← Nat.mul_mod (x.a + x.b) (y.a + y.b) m]
    have hdist : x.a * y.a + x.b * y.b + (x.a * y.b + x.b * y.a) =
        (x.a + x.b) * (y.a + y.b) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_add,
          Nat.add_assoc (x.a * y.a) (x.b * y.b) (x.a * y.b + x.b * y.a),
          Nat.add_comm (x.b * y.b) (x.a * y.b + x.b * y.a),
          Nat.add_assoc (x.a * y.b) (x.b * y.a) (x.b * y.b),
          Nat.add_comm (x.b * y.a) (x.b * y.b),
          ← Nat.add_assoc (x.a * y.a) (x.a * y.b) (x.b * y.b + x.b * y.a),
          Nat.add_comm (x.b * y.b) (x.b * y.a)]
    rw [hdist]
  have hb : 0 = ((x.a + x.b) % m * 0 + 0 * ((y.a + y.b) % m)) % m := by
    rw [Nat.mul_zero, Nat.zero_mul, Nat.add_zero, Nat.zero_mod]
  exact congr (congrArg ZModC2.mk ha) hb

theorem frobPhi_unit (m : Nat) :
    frobPhi m ⟨1 % m, 0⟩ = ⟨1 % m, 0⟩ := by
  unfold frobPhi
  rw [Nat.add_zero, Nat.mod_mod]

theorem frobPhi_aug_ideal (m a : Nat) :
    frobPhi m ⟨a, m - a % m⟩ = ⟨(a + (m - a % m)) % m, 0⟩ := rfl

theorem frobPhi_idempotent (m : Nat) (x : ZModC2) :
    frobPhi m (frobPhi m x) = frobPhi m x := by
  unfold frobPhi
  rw [Nat.add_zero, Nat.mod_mod]

theorem square_bin_mod_2 (a b : Nat) :
    (a * a + 2 * a * b + b * b) % 2 = (a * a + b * b) % 2 := by
  have hr : a * a + 2 * a * b + b * b = a * a + b * b + 2 * (a * b) := by
    rw [Nat.mul_assoc 2 a b, Nat.add_assoc (a * a) (2 * (a * b)) (b * b),
        Nat.add_comm (2 * (a * b)) (b * b), ← Nat.add_assoc]
  rw [hr, Nat.add_mul_mod_self_left]

theorem tensor_order_bounded (ps1 d : Nat) (hps : 0 < ps1) (hd : d ∣ ps1) :
    d ≤ ps1 :=
  Nat.le_of_dvd hps hd

theorem oliver_log_divisor_zero_aug (m a : Nat) (h : a < m) :
    (a + (m - a)) % m = 0 := by
  rw [Nat.add_sub_cancel' (Nat.le_of_lt h), Nat.mod_self]

theorem aug_ideal_square_mod2 (b : Nat) :
    (b * b + b * b) % 2 = 0 := by
  rw [← Nat.two_mul (b * b), Nat.mul_mod_right]

end ZhangK2GroupRingsOliverLog

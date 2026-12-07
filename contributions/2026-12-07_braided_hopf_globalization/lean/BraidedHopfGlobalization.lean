namespace BraidedHopfGlobalization

/-- Cyclic index `(a + b) mod 3` for the concrete finite Hopf algebra `Q[C_3]`. -/
def c3Add (a b : Nat) : Nat := (a + b) % 3

/-- Cyclic shift action on 3-component vectors `E = Q^3` (`vec` represented over `Int`). -/
def shift3 (k : Nat) (v0 v1 v2 : Int) : Int × Int × Int :=
  match k % 3 with
  | 0 => (v0, v1, v2)
  | 1 => (v2, v0, v1)
  | _ => (v1, v2, v0)

/-- Projection onto the ideal `I = Q x Q x {0}` via central idempotent `e = (1, 1, 0)`. -/
def idealProj (v : Int × Int × Int) : Int × Int × Int :=
  (v.1, v.2.1, 0)

/-- Partial left action `gamma(k, a) = e * (g^k . a)` (`prop:partialization`). -/
def gamma3 (k : Nat) (a0 a1 : Int) : Int × Int × Int :=
  idealProj (shift3 k a0 a1 0)

/-- Transpose `theta_0(a)` sends `m in {0, 1, 2}` to `gamma(m, a)`. -/
def theta0 (a0 a1 : Int) (m : Nat) : Int × Int × Int :=
  gamma3 m a0 a1

/-- Canonical global shift `delta(k, a)(m) = gamma(m + k, a)` inside `Hom(H, I)`. -/
def delta3 (k : Nat) (a0 a1 : Int) (m : Nat) : Int × Int × Int :=
  gamma3 (m + k) a0 a1

/-- Retraction `pi(f) = f(0)` corresponding to `eval_{H, A} o (u_H ot id)`. -/
def piRetract (f : Nat -> Int × Int × Int) : Int × Int × Int := f 0

/-- Componentwise multiplication on `E = Q^3`. -/
def mul3 (x y : Int × Int × Int) : Int × Int × Int :=
  (x.1 * y.1, x.2.1 * y.2.1, x.2.2 * y.2.2)

/-- Right ideal action `rho(a, b) = m_A(a, pi(b))`. -/
def rhoAction (a : Int × Int × Int) (b : Nat -> Int × Int × Int) : Int × Int × Int :=
  mul3 a (piRetract b)

/-- Braided `Z/2Z`-parity Koszul sign `(-1)^(p*q)`. -/
def braidSign (p q : Bool) : Int :=
  if p && q then -1 else 1

theorem pa1_unital (a0 a1 : Int) :
    gamma3 0 a0 a1 = (a0, a1, 0) := rfl

theorem retraction_theta0 (a0 a1 : Int) :
    piRetract (theta0 a0 a1) = (a0, a1, 0) := rfl

theorem retraction_delta (k : Nat) (a0 a1 : Int) :
    piRetract (delta3 k a0 a1) = gamma3 k a0 a1 := by
  change gamma3 (0 + k) a0 a1 = gamma3 k a0 a1
  rw [Nat.zero_add]

theorem gamma3_period (k : Nat) (a0 a1 : Int) :
    gamma3 (k + 3) a0 a1 = gamma3 k a0 a1 := by
  change idealProj (shift3 (k + 3) a0 a1 0) = idealProj (shift3 k a0 a1 0)
  change idealProj (match (k + 3) % 3 with | 0 => (a0, a1, 0) | 1 => (0, a0, a1) | _ => (a1, 0, a0)) =
    idealProj (match k % 3 with | 0 => (a0, a1, 0) | 1 => (0, a0, a1) | _ => (a1, 0, a0))
  rw [Nat.add_mod_right]

theorem shift3_mod (k : Nat) (v0 v1 v2 : Int) :
    shift3 (k % 3) v0 v1 v2 = shift3 k v0 v1 v2 := by
  change (match (k % 3) % 3 with | 0 => (v0, v1, v2) | 1 => (v2, v0, v1) | _ => (v1, v2, v0)) =
    (match k % 3 with | 0 => (v0, v1, v2) | 1 => (v2, v0, v1) | _ => (v1, v2, v0))
  rw [Nat.mod_mod]

theorem ideal_idempotent (v : Int × Int × Int) :
    idealProj (idealProj v) = idealProj v := rfl

theorem mul3_comm (x y : Int × Int × Int) :
    mul3 x y = mul3 y x := by
  change (x.1 * y.1, x.2.1 * y.2.1, x.2.2 * y.2.2) = (y.1 * x.1, y.2.1 * x.2.1, y.2.2 * x.2.2)
  rw [Int.mul_comm x.1 y.1, Int.mul_comm x.2.1 y.2.1, Int.mul_comm x.2.2 y.2.2]

theorem mul3_assoc (x y z : Int × Int × Int) :
    mul3 (mul3 x y) z = mul3 x (mul3 y z) := by
  change ((x.1 * y.1) * z.1, (x.2.1 * y.2.1) * z.2.1, (x.2.2 * y.2.2) * z.2.2) =
    (x.1 * (y.1 * z.1), x.2.1 * (y.2.1 * z.2.1), x.2.2 * (y.2.2 * z.2.2))
  rw [Int.mul_assoc x.1 y.1 z.1, Int.mul_assoc x.2.1 y.2.1 z.2.1, Int.mul_assoc x.2.2 y.2.2 z.2.2]

theorem rho_ideal_unit_compat (a0 a1 b0 b1 : Int) :
    rhoAction (a0, a1, 0) (theta0 b0 b1) = mul3 (a0, a1, 0) (b0, b1, 0) := rfl

theorem rho_ideal_assoc (a : Int × Int × Int) (b1 b2 : Nat -> Int × Int × Int) :
    rhoAction (rhoAction a b1) b2 = mul3 a (piRetract (fun m => mul3 (b1 m) (b2 m))) := by
  change mul3 (mul3 a (b1 0)) (b2 0) = mul3 a (mul3 (b1 0) (b2 0))
  exact mul3_assoc a (b1 0) (b2 0)

theorem delta_shift_equivariant (k j m : Nat) (a0 a1 : Int) :
    delta3 j a0 a1 (m + k) = delta3 (j + k) a0 a1 m := by
  change gamma3 ((m + k) + j) a0 a1 = gamma3 (m + (j + k)) a0 a1
  rw [Nat.add_assoc m k j, Nat.add_comm k j]

theorem pa2_k0 (a0 a1 b0 b1 : Int) :
    gamma3 0 (a0 * b0) (a1 * b1) = mul3 (gamma3 0 a0 a1) (gamma3 0 b0 b1) := by
  change (a0 * b0, a1 * b1, 0) = (a0 * b0, a1 * b1, 0 * 0)
  rfl

theorem pa2_k1 (a0 a1 b0 b1 : Int) :
    gamma3 1 (a0 * b0) (a1 * b1) = mul3 (gamma3 1 a0 a1) (gamma3 1 b0 b1) := by
  change (0, a0 * b0, 0) = (0 * 0, a0 * b0, 0 * 0)
  rfl

theorem pa2_k2 (a0 a1 b0 b1 : Int) :
    gamma3 2 (a0 * b0) (a1 * b1) = mul3 (gamma3 2 a0 a1) (gamma3 2 b0 b1) := by
  change (a1 * b1, 0, 0) = (a1 * b1, 0 * 0, 0 * 0)
  rfl

theorem pa3_k1_k1 (a0 a1 : Int) :
    gamma3 1 (gamma3 1 a0 a1).1 (gamma3 1 a0 a1).2.1 =
      mul3 (gamma3 1 1 1) (gamma3 2 a0 a1) := by
  change (0, 0, 0) = (0 * a1, 1 * 0, 0 * 0)
  rw [Int.zero_mul, Int.mul_zero, Int.zero_mul]

theorem pa3_k1_k2 (a0 a1 : Int) :
    gamma3 1 (gamma3 2 a0 a1).1 (gamma3 2 a0 a1).2.1 =
      mul3 (gamma3 1 1 1) (gamma3 3 a0 a1) := by
  change (0, a1, 0) = (0 * a0, 1 * a1, 0 * 0)
  rw [Int.zero_mul, Int.one_mul, Int.zero_mul]

theorem braidSign_symm (p q : Bool) : braidSign p q = braidSign q p := by
  cases p <;> cases q <;> rfl

theorem braidSign_involutive (p q : Bool) :
    braidSign p q * braidSign p q = 1 := by
  cases p <;> cases q <;> decide

theorem c3Add_assoc (a b c : Nat) :
    c3Add (c3Add a b) c = c3Add a (c3Add b c) := by
  change ((a + b) % 3 + c) % 3 = (a + (b + c) % 3) % 3
  rw [Nat.mod_add_mod, Nat.add_mod_mod, Nat.add_assoc]

theorem c3Add_comm (a b : Nat) : c3Add a b = c3Add b a := by
  change (a + b) % 3 = (b + a) % 3
  rw [Nat.add_comm]

end BraidedHopfGlobalization

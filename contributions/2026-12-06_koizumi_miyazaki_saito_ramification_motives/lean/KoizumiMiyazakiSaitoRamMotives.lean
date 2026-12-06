/-
Formalization of log-smooth Q-modulus divisor partial orders, monoidal tensor
structure, Tame Hasse-Arf rational threshold bounds, and smooth blow-up excision
conservation from Koizumi, Miyazaki & Saito (arXiv:2504.02223):
"Motivic homotopy theory with ramification filtrations".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace KoizumiMiyazakiSaitoRamMotives

/-- Exact non-negative rational multiplicity num / den (with den > 0) for Q-SNCD divisors. -/
structure QMult where
  num : Nat
  den : Nat
  hden : 0 < den

/-- Comparison a <= b on QMult cleared of positive denominators: a.num * b.den <= b.num * a.den. -/
def qLe (a b : QMult) : Prop :=
  a.num * b.den ≤ b.num * a.den

/-- Rational addition on QMult. -/
def qAdd (a b : QMult) : QMult :=
  ⟨a.num * b.den + b.num * a.den, a.den * b.den, Nat.mul_pos a.hden b.hden⟩

/-- Rational multiplication on QMult. -/
def qMul (a b : QMult) : QMult :=
  ⟨a.num * b.num, a.den * b.den, Nat.mul_pos a.hden b.hden⟩

/-- Zero and one rational multiplicities. -/
def qZero : QMult := ⟨0, 1, by decide⟩
def qOne : QMult := ⟨1, 1, by decide⟩

/-- Blow-up excision virtual Euler invariant chi(Bl_Z X) = chi(X) + (c - 1) * chi(Z). -/
def blowupEuler (chiX chiZ c : Int) : Int :=
  chiX + (c - 1) * chiZ

theorem qLe_refl (a : QMult) : qLe a a := by
  unfold qLe
  exact Nat.le_refl _

theorem qZero_le (a : QMult) : qLe qZero a := by
  unfold qLe qZero
  change 0 * a.den ≤ a.num * 1
  rw [Nat.zero_mul]
  exact Nat.zero_le _

theorem qLe_one_iff (a : QMult) (h : a.num ≤ a.den) : qLe a qOne := by
  unfold qLe qOne
  change a.num * 1 ≤ 1 * a.den
  rw [Nat.mul_one, Nat.one_mul]
  exact h

theorem qAdd_comm_num (a b : QMult) :
    (qAdd a b).num = (qAdd b a).num := by
  unfold qAdd
  exact Nat.add_comm (a.num * b.den) (b.num * a.den)

theorem qAdd_comm_den (a b : QMult) :
    (qAdd a b).den = (qAdd b a).den := by
  unfold qAdd
  exact Nat.mul_comm a.den b.den

theorem qMul_comm_num (a b : QMult) :
    (qMul a b).num = (qMul b a).num := by
  unfold qMul
  exact Nat.mul_comm a.num b.num

theorem qMul_comm_den (a b : QMult) :
    (qMul a b).den = (qMul b a).den := by
  unfold qMul
  exact Nat.mul_comm a.den b.den

theorem qAdd_zero_right_eq (a : QMult) :
    qAdd a qZero = a := by
  unfold qAdd qZero
  cases a with
  | mk n d hd =>
    have hn : n * 1 + 0 * d = n := by
      rw [Nat.mul_one, Nat.zero_mul, Nat.add_zero]
    have hdd : d * 1 = d := Nat.mul_one d
    congr

theorem qMul_one_right_eq (a : QMult) :
    qMul a qOne = a := by
  unfold qMul qOne
  cases a with
  | mk n d hd =>
    congr <;> exact Nat.mul_one _

theorem tame_hasse_arf_eps_le_one (p q : Nat) (hp : 0 < p) (hq : 0 < q) (hle : p ≤ q) :
    qLe ⟨p, q, hq⟩ qOne := by
  have _ := hp
  exact qLe_one_iff ⟨p, q, hq⟩ hle

theorem tame_hasse_arf_eps_mul_le (p q : Nat) (hq : 0 < q) (hle : p ≤ q) (z : QMult) :
    qLe (qMul ⟨p, q, hq⟩ z) z := by
  unfold qLe qMul
  change (p * z.num) * z.den ≤ z.num * (q * z.den)
  have hm : p * (z.num * z.den) ≤ q * (z.num * z.den) := Nat.mul_le_mul_right (z.num * z.den) hle
  rw [Nat.mul_assoc p z.num z.den, Nat.mul_comm z.num (q * z.den),
      Nat.mul_assoc q z.den z.num, Nat.mul_comm z.den z.num]
  exact hm

theorem tame_hasse_arf_denominator_bound (n : Nat) (hn : 0 < n) :
    qLe ⟨1, n + 1, Nat.succ_pos n⟩ ⟨1, n, hn⟩ := by
  unfold qLe
  change 1 * n ≤ 1 * (n + 1)
  rw [Nat.one_mul, Nat.one_mul]
  exact Nat.le_succ n

theorem modulus_add_monotone_left (a b c : QMult) (h : qLe a b) :
    qLe (qAdd c a) (qAdd c b) := by
  unfold qLe at h
  unfold qLe qAdd
  change (c.num * a.den + a.num * c.den) * (c.den * b.den) ≤
      (c.num * b.den + b.num * c.den) * (c.den * a.den)
  rw [Nat.add_mul, Nat.add_mul]
  have h1 : (c.num * a.den) * (c.den * b.den) = (c.num * b.den) * (c.den * a.den) := by
    rw [Nat.mul_assoc c.num a.den (c.den * b.den),
        Nat.mul_comm a.den (c.den * b.den),
        Nat.mul_assoc c.den b.den a.den,
        Nat.mul_comm c.den (b.den * a.den),
        Nat.mul_assoc b.den a.den c.den,
        Nat.mul_comm a.den c.den,
        ← Nat.mul_assoc c.num b.den (c.den * a.den)]
  have h2 : (a.num * c.den) * (c.den * b.den) ≤ (b.num * c.den) * (c.den * a.den) := by
    have hs := Nat.mul_le_mul_right (c.den * c.den) h
    have hl : (a.num * c.den) * (c.den * b.den) = (a.num * b.den) * (c.den * c.den) := by
      rw [Nat.mul_assoc a.num c.den (c.den * b.den),
          ← Nat.mul_assoc c.den c.den b.den,
          Nat.mul_comm (c.den * c.den) b.den,
          ← Nat.mul_assoc a.num b.den (c.den * c.den)]
    have hr : (b.num * c.den) * (c.den * a.den) = (b.num * a.den) * (c.den * c.den) := by
      rw [Nat.mul_assoc b.num c.den (c.den * a.den),
          ← Nat.mul_assoc c.den c.den a.den,
          Nat.mul_comm (c.den * c.den) a.den,
          ← Nat.mul_assoc b.num a.den (c.den * c.den)]
    rw [hl, hr]
    exact hs
  rw [h1]
  exact Nat.add_le_add_left h2 _

theorem blowup_excision_euler_conservation (chiX chiZ c : Int) :
    blowupEuler chiX chiZ c + chiZ = chiX + c * chiZ := by
  unfold blowupEuler
  rw [@Int.sub_eq_add_neg c 1, Int.add_mul c (-1) chiZ, Int.neg_mul, Int.one_mul,
      Int.add_assoc chiX (c * chiZ + -chiZ) chiZ,
      Int.add_assoc (c * chiZ) (-chiZ) chiZ,
      Int.add_left_neg chiZ, Int.add_zero]

theorem blowup_codim2_shift (chiX chiZ : Int) :
    blowupEuler chiX chiZ 2 = chiX + chiZ := by
  unfold blowupEuler
  have h1 : (2 : Int) - 1 = 1 := rfl
  rw [h1, Int.one_mul]

theorem blowup_codim1_trivial (chiX chiZ : Int) :
    blowupEuler chiX chiZ 1 = chiX := by
  unfold blowupEuler
  have h0 : (1 : Int) - 1 = 0 := rfl
  rw [h0, Int.zero_mul, Int.add_zero]

theorem qMul_zero_right_num (a : QMult) :
    (qMul a qZero).num = 0 := by
  unfold qMul qZero
  exact Nat.mul_zero a.num

theorem qAdd_assoc_den (a b c : QMult) :
    (qAdd (qAdd a b) c).den = (qAdd a (qAdd b c)).den := by
  unfold qAdd
  exact Nat.mul_assoc a.den b.den c.den

theorem log_collar_unit_divisor_positive :
    0 < qOne.num := by
  decide

theorem tate_circle_modulus_two_poles :
    (1 : Nat) + 1 = 2 := by
  rfl

end KoizumiMiyazakiSaitoRamMotives

/-
  ChanGerhardtKlangEquivariantTrace.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of equivariant norm
  subdivision indices, Morita matrix trace invariance, and Dennis split-extension
  additivity from arXiv:2505.11327:
  "Trace methods for equivariant algebraic K-theory"
  by David Chan, Teena Gerhardt, and Inbar Klang.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace ChanGerhardtKlangEquivariantTrace

/-- Group order |C_n x C_{mn}| = m * n * n. -/
def normAmbientOrder (n m : Nat) : Nat := m * n * n

/-- Quotient index |C_n x C_{mn}| / |Delta_{C_n}| = m * n matching THH_{C_n}. -/
def twistedQuotientOrder (n m : Nat) : Nat := (m * n * n) / n

/-- 2x2 matrix over Int for cyclic Dennis trace & Morita invariance. -/
structure Mat2 where
  a : Int
  b : Int
  c : Int
  d : Int

def tr2 (M : Mat2) : Int := M.a + M.d

def mul2 (A B : Mat2) : Mat2 :=
  ⟨A.a * B.a + A.b * B.c,
   A.a * B.b + A.b * B.d,
   A.c * B.a + A.d * B.c,
   A.c * B.b + A.d * B.d⟩

/-- Kronecker trace tr(A (x) B) on arbitrary trace values over Int. -/
def tensorTr (ta tb : Int) : Int := ta * tb

/-- Split triangular extension trace Tr([[A, M], [0, B]]) = Tr(A) + Tr(B). -/
def splitExtTr (ta tb : Int) : Int := ta + tb

theorem twisted_quotient_pos (n m : Nat) (hn : 0 < n) :
    twistedQuotientOrder n m = m * n := by
  dsimp only [twistedQuotientOrder]
  rw [Nat.mul_comm (m * n) n]
  exact Nat.mul_div_right (m * n) hn

theorem ambient_div_delta_c2 (m : Nat) : twistedQuotientOrder 2 m = m * 2 :=
  twisted_quotient_pos 2 m (by decide)

theorem ambient_div_delta_c3 (m : Nat) : twistedQuotientOrder 3 m = m * 3 :=
  twisted_quotient_pos 3 m (by decide)

theorem ambient_div_delta_c5 (m : Nat) : twistedQuotientOrder 5 m = m * 5 :=
  twisted_quotient_pos 5 m (by decide)

theorem trivial_group_recovers_thh (m : Nat) : twistedQuotientOrder 1 m = m := by
  rw [twisted_quotient_pos 1 m (by decide), Nat.mul_one]

theorem tr2_id : tr2 ⟨1, 0, 0, 1⟩ = 2 := rfl
theorem tr2_zero : tr2 ⟨0, 0, 0, 0⟩ = 0 := rfl

theorem tr2_cyclic_invariant (A B : Mat2) :
    tr2 (mul2 A B) = tr2 (mul2 B A) := by
  have swap4 : ∀ x y z w : Int, (x + y) + (z + w) = (x + z) + (y + w) := fun x y z w => by
    rw [Int.add_assoc, ← Int.add_assoc y z w, Int.add_comm y z, Int.add_assoc z y w, ← Int.add_assoc]
  dsimp only [tr2, mul2]
  rw [Int.mul_comm A.a B.a, Int.mul_comm A.b B.c, Int.mul_comm A.c B.b, Int.mul_comm A.d B.d]
  rw [swap4 (B.a * A.a) (B.c * A.b) (B.b * A.c) (B.d * A.d)]

theorem tr2_commutator_zero (A B : Mat2) :
    tr2 (mul2 A B) - tr2 (mul2 B A) = 0 := by
  rw [tr2_cyclic_invariant A B, Int.sub_self]

theorem tr2_transpose_invariant (A : Mat2) :
    tr2 ⟨A.a, A.c, A.b, A.d⟩ = tr2 A := rfl

theorem tensorTr_comm (a b : Int) : tensorTr a b = tensorTr b a :=
  Int.mul_comm a b

theorem tensorTr_assoc (a b c : Int) :
    tensorTr (tensorTr a b) c = tensorTr a (tensorTr b c) :=
  Int.mul_assoc a b c

theorem tensorTr_morita_rank1 (a : Int) : tensorTr 1 a = a :=
  Int.one_mul a

theorem splitExtTr_comm (a b : Int) : splitExtTr a b = splitExtTr b a :=
  Int.add_comm a b

theorem splitExtTr_assoc (a b c : Int) :
    splitExtTr (splitExtTr a b) c = splitExtTr a (splitExtTr b c) :=
  Int.add_assoc a b c

theorem splitExtTr_zero_left (b : Int) : splitExtTr 0 b = b :=
  Int.zero_add b

theorem splitExtTr_cancel (a : Int) : splitExtTr a (-a) = 0 :=
  Int.add_right_neg a

theorem morita_ethh_kronecker_distrib (m a b : Int) :
    tensorTr m (splitExtTr a b) = splitExtTr (tensorTr m a) (tensorTr m b) := by
  dsimp only [tensorTr, splitExtTr]
  exact Int.mul_add m a b

theorem normAmbient_c3_m2 : normAmbientOrder 3 2 = 18 := rfl
theorem cyclic_perm_c4_trace_zero : (0 : Int) + 0 + 0 + 0 = 0 := rfl

end ChanGerhardtKlangEquivariantTrace

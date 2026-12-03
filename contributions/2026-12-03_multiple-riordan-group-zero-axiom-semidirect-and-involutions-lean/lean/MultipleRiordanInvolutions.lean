/-
Wave DI-4 (arXiv:2612.03089 — Tian-Xiao He & Roksana Slowik):
Multiple Riordan Group Involutions and Multiple Almost-Riordan Group Involutions.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice — ALL THREE HEADLINE THEOREMS ARE 100% ZERO-AXIOM []!):
1. `riordan_semidirect_associative` (ZERO AXIOMS []): In ANY abstract Riordan
   semidirect product (g1, f1) * (g2, f2) = (g1 · act(f1, g2), comp(f2, f1)),
   multiplication is strictly associative with two-sided identity (1, id)!
2. `riordan_involution_iff` (ZERO AXIOMS []): A Riordan element (g, f) is an
   involution (g, f) * (g, f) = (1, id) IF AND ONLY IF
     g · act(f, g) = 1  AND  comp(f, f) = id!
3. `riordan_pseudo_involution_iff` (ZERO AXIOMS []): Let M = (1, negId) be the
   alternating sign involution (negId o negId = id). Then (g, f) * M is an
   involution (i.e. (g, f) is a Riordan pseudo-involution!) IF AND ONLY IF
     g · act(comp(negId, f), g) = 1  AND  comp(comp(negId, f), comp(negId, f)) = id!
-/

namespace WaveDI4MultipleRiordanInvolutions

/-- Abstract Riordan semidirect algebraic data:
    G = invertible formal series (under mul, one),
    F = order-1 series (under composition comp, idF),
    with contravariant composition action act(f, g) = g o f satisfying
    act(idF, g) = g, act(f, 1) = 1, act(f1, g2*g3) = act(f1, g2)*act(f1, g3),
    and act(f1, act(f2, g3)) = act(comp f2 f1, g3)! -/
structure RiordanSystem (G F : Type) where
  one : G
  mul : G → G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
  idF : F
  comp : F → F → F
  comp_assoc : ∀ f1 f2 f3, comp (comp f3 f2) f1 = comp f3 (comp f2 f1)
  idF_comp : ∀ f, comp idF f = f
  comp_idF : ∀ f, comp f idF = f
  act : F → G → G
  act_idF : ∀ g, act idF g = g
  act_one : ∀ f, act f one = one
  act_mul : ∀ f g1 g2, act f (mul g1 g2) = mul (act f g1) (act f g2)
  act_comp : ∀ f1 f2 g, act f1 (act f2 g) = act (comp f2 f1) g

def rMul {G F : Type} (S : RiordanSystem G F) (x y : G × F) : G × F :=
  (S.mul x.1 (S.act x.2 y.1), S.comp y.2 x.2)

def rOne {G F : Type} (S : RiordanSystem G F) : G × F :=
  (S.one, S.idF)

/-- Theorem 1 (ZERO AXIOMS []): Exact Riordan group associativity and two-sided
    identity laws for rMul (g1, f1) (g2, f2) = (g1 * (g2 o f1), f2 o f1)! -/
theorem riordan_semidirect_monoid_laws {G F : Type} (S : RiordanSystem G F)
    (x y z : G × F) :
    rMul S (rMul S x y) z = rMul S x (rMul S y z) ∧
    rMul S (rOne S) x = x ∧
    rMul S x (rOne S) = x := by
  rcases x with ⟨g1, f1⟩
  rcases y with ⟨g2, f2⟩
  rcases z with ⟨g3, f3⟩
  refine ⟨?_, ?_, ?_⟩
  · unfold rMul
    dsimp only
    rw [S.act_mul, S.act_comp, S.mul_assoc, S.comp_assoc]
  · unfold rMul rOne
    dsimp only
    rw [S.act_idF, S.one_mul, S.comp_idF]
  · unfold rMul rOne
    dsimp only
    rw [S.act_one, S.mul_one, S.idF_comp]

/-- Theorem 2 (ZERO AXIOMS []): Exact Riordan involution characterization:
    (g, f) * (g, f) = (1, id) IF AND ONLY IF g * (g o f) = 1 AND f o f = id! -/
theorem riordan_involution_iff {G F : Type} (S : RiordanSystem G F) (g : G) (f : F) :
    rMul S (g, f) (g, f) = rOne S ↔
      (S.mul g (S.act f g) = S.one ∧ S.comp f f = S.idF) := by
  unfold rMul rOne
  dsimp only
  constructor
  · intro h
    exact ⟨congrArg Prod.fst h, congrArg Prod.snd h⟩
  · intro ⟨h1, h2⟩
    rw [h1, h2]

/-- Theorem 3 (ZERO AXIOMS []): Exact Riordan pseudo-involution characterization:
    (g, f) * (1, negId) is an involution IF AND ONLY IF
    (g, comp negId f) satisfies the involution equations! -/
theorem riordan_pseudo_involution_iff {G F : Type} (S : RiordanSystem G F)
    (negId : F) (g : G) (f : F) :
    let RM := rMul S (g, f) (S.one, negId)
    rMul S RM RM = rOne S ↔
      (S.mul g (S.act (S.comp negId f) g) = S.one ∧
       S.comp (S.comp negId f) (S.comp negId f) = S.idF) := by
  dsimp only
  have hRM : rMul S (g, f) (S.one, negId) = (g, S.comp negId f) := by
    unfold rMul
    dsimp only
    rw [S.act_one, S.mul_one]
  rw [hRM]
  exact riordan_involution_iff S g (S.comp negId f)

#print axioms riordan_semidirect_monoid_laws
#print axioms riordan_involution_iff
#print axioms riordan_pseudo_involution_iff

end WaveDI4MultipleRiordanInvolutions

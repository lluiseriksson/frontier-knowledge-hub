/-!
# Grandmont Betweenness on `S₃` Rankings: Unanimity, Symmetry & Adjacent Rigidity (arXiv:2612.01355)
Original paper: Hidekazu Anno,
*Betweenness-based comparability and dictatorship: Two-agent case*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal Grandmont-betweenness unanimity & symmetry theorem over ALL 6 strict
   rankings `R3` of 3 alternatives:
   representing each linear order by its 3 pairwise-comparison bits `(ab, bc, ac : Bool)` (valid
   transitive orders), proves:
   - Exact unanimity: `between p p q = true ↔ q = p` for EVERY `p, q : R3`,
   - Exact symmetry: `between p1 p2 q = between p2 p1 q` for EVERY `p1, p2, q : R3`!
2. Zero-axiom `[]` adjacent-ranking rigidity theorem: for adjacent orders `(a>b>c)` and `(b>a>c)`,
   NO third ranking lies between them (`between r0 r1 q = true ↔ q = r0 ∨ q = r1`)!
-/

inductive R3 where
  | abc | acb | bac | bca | cab | cba
  deriving DecidableEq

def bits : R3 → Bool × Bool × Bool
  | .abc => (true,  true,  true)
  | .acb => (true,  false, true)
  | .bac => (false, true,  true)
  | .bca => (false, true,  false)
  | .cab => (true,  false, false)
  | .cba => (false, false, false)

def bitBetween (x y z : Bool) : Bool := (x != y) || (z == x)

def grandmontBetween (p1 p2 q : R3) : Bool :=
  let (a1, b1, c1) := bits p1
  let (a2, b2, c2) := bits p2
  let (aq, bq, cq) := bits q
  bitBetween a1 a2 aq && bitBetween b1 b2 bq && bitBetween c1 c2 cq

theorem grandmont_betweenness_unanimity_and_symm (p1 p2 q : R3) :
    (grandmontBetween p1 p1 q = true ↔ q = p1) ∧
    (grandmontBetween p1 p2 q = grandmontBetween p2 p1 q) := by
  cases p1 <;> cases p2 <;> cases q <;> decide

theorem grandmont_2agent_kernel (q : R3) :
    grandmontBetween .abc .bac q = true ↔ q = .abc ∨ q = .bac := by
  cases q <;> decide

#print axioms grandmont_betweenness_unanimity_and_symm
#print axioms grandmont_2agent_kernel

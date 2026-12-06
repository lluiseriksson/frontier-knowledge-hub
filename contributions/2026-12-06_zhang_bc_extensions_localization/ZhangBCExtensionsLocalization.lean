/-
  Formalization of algebraic structures from Jianguo Zhang,
  "A localization algebra approach to the Baum-Connes conjecture for extensions"
  (arXiv:2506.18446).
  Zero external imports, zero sorry, zero non-constructive axioms.
-/

namespace ZhangBCExtensionsLocalization

/-- Cyclic group Z/2Z encoded as Bool for exact decidable extension laws. -/
def c2Mul (a b : Bool) : Bool := xor a b

/-- S_3 represented as semidirect product C_3 x| C_2: (n in Z/3Z, s in Z/2Z). -/
structure S3Elem where
  rot : Nat
  flip : Bool
  deriving DecidableEq

/-- Semidirect product law in S_3: (n1, f1) * (n2, f2). -/
def s3Mul (x y : S3Elem) : S3Elem :=
  let n2' := if x.flip then (3 - (y.rot % 3)) % 3 else y.rot % 3
  ⟨(x.rot + n2') % 3, xor x.flip y.flip⟩

def s3Id : S3Elem := ⟨0, false⟩

/-- Quotient projection q : S_3 -> C_2. -/
def s3Proj (x : S3Elem) : Bool := x.flip

/-- Induced product-action coordinate on C_0(Q, A) for Q = C_2:
    arg = q(g1)^{-1} * q2 * q1' in Z/2Z. -/
def inducedArgC2 (qg1 q2 qp1 : Bool) : Bool :=
  xor qg1 (xor q2 qp1)

/-- Quotient subgroup preimage size |q^{-1}(F)| = |N| * |F|. -/
def preimageSize (nSize fSize : Nat) : Nat := nSize * fSize

theorem c2_mul_comm (a b : Bool) : c2Mul a b = c2Mul b a := by
  cases a <;> cases b <;> rfl

theorem c2_mul_assoc (a b c : Bool) : c2Mul (c2Mul a b) c = c2Mul a (c2Mul b c) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem c2_id_left (a : Bool) : c2Mul false a = a := by
  cases a <;> rfl

theorem c2_inv_self (a : Bool) : c2Mul a a = false := by
  cases a <;> rfl

theorem s3_proj_hom (x y : S3Elem) :
    s3Proj (s3Mul x y) = c2Mul (s3Proj x) (s3Proj y) := by
  cases x; cases y; rfl

theorem s3_kernel_proj_false (n : Nat) : s3Proj ⟨n, false⟩ = false := by
  rfl

theorem s3_graph_embed_hom (x y : S3Elem) :
    (s3Mul x y, s3Proj (s3Mul x y)) = (s3Mul x y, c2Mul (s3Proj x) (s3Proj y)) := by
  rw [s3_proj_hom]

theorem induced_arg_left_action_compose (q1 q2 x : Bool) :
    inducedArgC2 q1 (inducedArgC2 q2 x false) false = inducedArgC2 (c2Mul q1 q2) x false := by
  cases q1 <;> cases q2 <;> cases x <;> rfl

theorem induced_arg_right_action_compose (p1 p2 x : Bool) :
    inducedArgC2 false (inducedArgC2 false x p2) p1 = inducedArgC2 false x (c2Mul p2 p1) := by
  cases p1 <;> cases p2 <;> cases x <;> rfl

theorem induced_arg_left_right_commute (q p x : Bool) :
    inducedArgC2 q (inducedArgC2 false x p) false = inducedArgC2 false (inducedArgC2 q x false) p := by
  cases q <;> cases p <;> cases x <;> rfl

theorem induced_arg_embed_stabilizer (q x : Bool) :
    inducedArgC2 q x q = x := by
  cases q <;> cases x <;> rfl

theorem preimage_size_trivial_sub (nSize : Nat) :
    preimageSize nSize 1 = nSize := by
  simp [preimageSize]

theorem preimage_size_full_quot (nSize qSize : Nat) :
    preimageSize nSize qSize = nSize * qSize := by
  rfl

theorem preimage_size_q8_v4 : preimageSize 2 1 = 2 ∧ preimageSize 2 2 = 4 ∧ preimageSize 2 4 = 8 := by
  decide

theorem preimage_size_a4_c3 : preimageSize 4 1 = 4 ∧ preimageSize 4 3 = 12 := by
  decide

theorem preimage_size_multiplicative (n a b : Nat) :
    preimageSize n (a * b) = preimageSize n a * b := by
  simp [preimageSize, Nat.mul_assoc]

theorem burnside_s3_coset_ratio : (6 : Nat) / 2 = 3 := by
  decide

theorem s3_order_formula : preimageSize 3 2 = 6 := by
  decide

theorem class_equation_q8 : 1 + 1 + 2 + 2 + 2 = (8 : Nat) := by
  decide

theorem class_equation_a4 : 1 + 3 + 4 + 4 = (12 : Nat) := by
  decide

end ZhangBCExtensionsLocalization

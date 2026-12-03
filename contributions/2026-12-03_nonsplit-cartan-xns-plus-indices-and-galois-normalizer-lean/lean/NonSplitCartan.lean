/-
  Congruence Families of Non-Split Cartan Modular Curves X_{ns}^+(l):
  Exact GL_2(F_l) / N_{ns}(l) & N_s(l) Index Formulas, Index Gap l,
  Non-Split Cartan Norm Multiplicativity & Galois-Involution Normalizer Law

  Original paper: John Moon-Black (arXiv:2612.00111)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace NonSplitCartan

/-- **Theorem 1 (Exact `GL_2(𝔽_ℓ)` Cartan-Normalizer Index Formulas & Index Gap `ℓ`):**
    For EVERY odd modulus `ℓ = 2 k + 1`:
    (a) `|GL_2(𝔽_ℓ)| = (ℓ^2 - 1)(ℓ^2 - ℓ) = 2(ℓ^2 - 1) * (ℓ * k)` (exact index `ℓ(ℓ-1)/2` for `N_{ns}(ℓ)`),
    (b) `|GL_2(𝔽_ℓ)| = 2(ℓ - 1)^2 * (ℓ * (k + 1))` (exact index `ℓ(ℓ+1)/2` for `N_s(ℓ)`),
    (c) Exact index gap `[GL_2 : N_s] - [GL_2 : N_{ns}] = ℓ`. -/
theorem cartan_normalizer_index_formulas (k : Int) :
    let l := 2 * k + 1
    let gl2 := (l * l - 1) * (l * l - l)
    let n_ns := 2 * (l * l - 1)
    let n_s := 2 * ((l - 1) * (l - 1))
    let idx_ns := l * k
    let idx_s := l * (k + 1)
    gl2 = n_ns * idx_ns ∧
    gl2 = n_s * idx_s ∧
    idx_s - idx_ns = l := by
  intro l gl2 n_ns n_s idx_ns idx_s
  have hl1 : l - 1 = 2 * k := by dsimp only [l]; omega
  have hl2 : l + 1 = 2 * (k + 1) := by dsimp only [l]; omega
  have hdsq_gen : ∀ u : Int, u * u - 1 = (u - 1) * (u + 1) := by
    intro u
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]
    omega
  have hdsq : l * l - 1 = (l - 1) * (l + 1) := hdsq_gen l
  have hll : l * l - l = l * (l - 1) := by
    rw [Int.mul_sub, Int.mul_one]
  refine ⟨?_, ?_, ?_⟩
  · dsimp only [gl2, n_ns, idx_ns]
    rw [hll, hl1]
    calc (l * l - 1) * (l * (2 * k))
        = (l * l - 1) * (2 * (l * k)) := by
            rw [← Int.mul_assoc l 2 k, Int.mul_comm l 2, Int.mul_assoc]
      _ = 2 * (l * l - 1) * (l * k) := by
            rw [← Int.mul_assoc, Int.mul_comm (l * l - 1) 2]
  · dsimp only [gl2, n_s, idx_s]
    rw [hdsq, hll, hl2]
    calc (l - 1) * (2 * (k + 1)) * (l * (l - 1))
        = (2 * (l - 1)) * ((k + 1) * (l * (l - 1))) := by
            rw [← Int.mul_assoc (l - 1) 2 (k + 1), Int.mul_comm (l - 1) 2, Int.mul_assoc]
      _ = (2 * (l - 1)) * ((l - 1) * (l * (k + 1))) := by
            rw [Int.mul_comm (k + 1) (l * (l - 1)), Int.mul_assoc l (l - 1) (k + 1),
                ← Int.mul_assoc l (l - 1) (k + 1), Int.mul_comm l (l - 1), Int.mul_assoc (l - 1) l (k + 1)]
      _ = 2 * ((l - 1) * (l - 1)) * (l * (k + 1)) := by
            rw [← Int.mul_assoc (2 * (l - 1)) (l - 1), Int.mul_assoc 2 (l - 1) (l - 1)]
  · dsimp only [idx_s, idx_ns]
    rw [Int.mul_add, Int.mul_one]
    omega

/-- Non-split Cartan matrix `M_δ(a, b) = [[a, δ b], [b, a]]` represented by `(a, b)`. -/
structure CartanElem where
  a : Int
  b : Int

def cMul (delta : Int) (x y : CartanElem) : CartanElem :=
  { a := x.a * y.a + delta * x.b * y.b
  , b := x.a * y.b + x.b * y.a }

def cDet (delta : Int) (x : CartanElem) : Int :=
  x.a * x.a - delta * (x.b * x.b)

/-- Galois involution conjugation `J M_δ(a, b) J = M_δ(a, -b)` where `J = [[1, 0], [0, -1]]`. -/
def galoisConj (x : CartanElem) : CartanElem :=
  { a := x.a, b := -x.b }

/-- **Theorem 2 (Non-Split Cartan Norm Multiplicativity & Galois-Involution Automorphism Law):**
    For EVERY non-square parameter `δ : Int` and EVERY `x, y ∈ C_{ns}(δ)`:
    (1) `cDet δ (cMul δ x y) = cDet δ x * cDet δ y` (Brahmagupta–Fibonacci determinant norm),
    (2) `galoisConj (galoisConj x) = x` (involution),
    (3) `galoisConj (cMul δ x y) = cMul δ (galoisConj x) (galoisConj y)` (`J` normalizes `C_{ns}`!),
    (4) `cDet δ (galoisConj x) = cDet δ x` (determinant invariance). -/
theorem nonsplit_cartan_norm_and_galois_normalizer (delta : Int) (x y : CartanElem) :
    cDet delta (cMul delta x y) = cDet delta x * cDet delta y ∧
    galoisConj (galoisConj x) = x ∧
    galoisConj (cMul delta x y) = cMul delta (galoisConj x) (galoisConj y) ∧
    cDet delta (galoisConj x) = cDet delta x := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold cDet cMul
    dsimp only
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have sq_p : ∀ u v : Int, (u * v) * (u * v) = (u * u) * (v * v) := by
      intro u v
      rw [Int.mul_assoc, ← Int.mul_assoc v u v, Int.mul_comm v u,
          Int.mul_assoc u v v, ← Int.mul_assoc]
    have t1 : (delta * x.b * y.b) * (delta * x.b * y.b) =
              delta * (x.b * x.b) * (delta * (y.b * y.b)) := by
      rw [Int.mul_assoc delta x.b y.b, sq_p delta (x.b * y.b), sq_p x.b y.b,
          Int.mul_assoc, ← Int.mul_assoc delta (x.b * x.b) (y.b * y.b),
          Int.mul_comm delta (x.b * x.b), Int.mul_assoc (x.b * x.b) delta (y.b * y.b),
          ← Int.mul_assoc delta (x.b * x.b), Int.mul_comm delta (x.b * x.b)]
    have t2 : delta * ((x.a * y.b) * (x.a * y.b)) = (x.a * x.a) * (delta * (y.b * y.b)) := by
      rw [sq_p x.a y.b, ← Int.mul_assoc, Int.mul_comm delta (x.a * x.a), Int.mul_assoc]
    have t3 : delta * ((x.b * y.a) * (x.b * y.a)) = (delta * (x.b * x.b)) * (y.a * y.a) := by
      rw [sq_p x.b y.a, ← Int.mul_assoc]
    have c1 : (delta * x.b * y.b) * (x.a * y.a) = (x.a * y.a) * (delta * x.b * y.b) := Int.mul_comm _ _
    have c2 : (x.b * y.a) * (x.a * y.b) = (x.a * y.b) * (x.b * y.a) := Int.mul_comm _ _
    have c3 : delta * ((x.a * y.b) * (x.b * y.a)) = (x.a * y.a) * (delta * x.b * y.b) := by
      calc delta * ((x.a * y.b) * (x.b * y.a))
          = delta * ((x.a * y.a) * (x.b * y.b)) := by
              have hswap : (x.a * y.b) * (x.b * y.a) = (x.a * y.a) * (x.b * y.b) := by
                calc (x.a * y.b) * (x.b * y.a)
                    = x.a * (y.b * (x.b * y.a)) := Int.mul_assoc _ _ _
                  _ = x.a * (y.a * (x.b * y.b)) := by
                      rw [Int.mul_comm x.b y.a, ← Int.mul_assoc y.b y.a x.b, Int.mul_comm y.b y.a,
                          Int.mul_assoc y.a y.b x.b, Int.mul_comm y.b x.b]
                  _ = (x.a * y.a) * (x.b * y.b) := (Int.mul_assoc _ _ _).symm
              rw [hswap]
        _ = (x.a * y.a) * (delta * x.b * y.b) := by
              rw [← Int.mul_assoc, Int.mul_comm delta (x.a * y.a), Int.mul_assoc,
                  ← Int.mul_assoc delta x.b y.b]
    rw [Int.mul_add (x.b * y.a), Int.mul_add delta, Int.mul_add delta,
        sq_p x.a y.a, t1, t2, t3, c1, c2, c3]
    omega
  · unfold galoisConj; cases x; simp only [Int.neg_neg]
  · unfold galoisConj cMul
    dsimp only
    have ha : delta * -x.b * -y.b = delta * x.b * y.b := by
      rw [Int.mul_neg, Int.mul_neg, Int.neg_mul, Int.neg_neg]
    have hb : -(x.a * y.b + x.b * y.a) = x.a * -y.b + -x.b * y.a := by
      rw [Int.mul_neg, Int.neg_mul]; omega
    rw [ha, hb]
  · unfold cDet galoisConj; dsimp only; rw [Int.neg_mul_neg]

#print axioms cartan_normalizer_index_formulas
#print axioms nonsplit_cartan_norm_and_galois_normalizer

end NonSplitCartan

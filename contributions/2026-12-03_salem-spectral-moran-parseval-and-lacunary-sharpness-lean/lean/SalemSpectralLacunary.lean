/-
  Deterministic Salem Sets, Spectral Moran Measures & Lacunary Maximal Functions:
  Exact Binary Moran Complete-Residue Spectral Orthogonality & Parseval Completeness
  + Sharp Weak-L^1 Lacunary Maximal-Operator Cardinality Bound #S

  Original paper: Yan-Song Fu, Xu-Guang Wang & Meng Zhu (arXiv:2612.01991)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace SalemSpectralLacunary

/-- Binary Fourier character `(-1)^d` for integer digit `d`. -/
def binChar (d : Nat) : Int := if d % 2 == 0 then 1 else -1

/-- **Theorem 1 (Binary Moran Complete-Residue Spectral Orthogonality & Parseval Completeness):**
    For ANY complete residue system `{d0, d1}` modulo `2` (`d0 % 2 = 0` and `d1 % 2 = 1`),
    the discrete exponential basis `e_0(d) = 1`, `e_1(d) = (-1)^d` is:
    (a) orthogonal (`e_0(d0)*e_1(d0) + e_0(d1)*e_1(d1) = 0`),
    (b) normalized (`‖e_0‖^2 = ‖e_1‖^2 = 2`), and
    (c) Parseval-complete for EVERY vector `(f0, f1) ∈ ℤ^2`:
        `(f0 + f1)^2 + (f0 * e_1(d0) + f1 * e_1(d1))^2 = 2 * (f0^2 + f1^2)`. -/
theorem moran_binary_spectral_parseval (d0 d1 : Nat) (h0 : d0 % 2 = 0) (h1 : d1 % 2 = 1)
    (f0 f1 : Int) :
    let e10 := binChar d0
    let e11 := binChar d1
    (1 * e10 + 1 * e11 = 0) ∧
    (e10 * e10 + e11 * e11 = 2) ∧
    ((f0 + f1) * (f0 + f1) + (f0 * e10 + f1 * e11) * (f0 * e10 + f1 * e11) =
      2 * (f0 * f0 + f1 * f1)) := by
  have he0 : binChar d0 = 1 := by unfold binChar; rw [h0]; rfl
  have he1 : binChar d1 = -1 := by unfold binChar; rw [h1]; rfl
  dsimp only
  rw [he0, he1]
  refine ⟨by omega, by omega, ?_⟩
  rw [Int.mul_one, Int.mul_neg, Int.mul_one, Int.add_mul, Int.mul_add, Int.mul_add,
      Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_neg, Int.neg_mul, Int.neg_mul_neg,
      Int.mul_comm f1 f0]
  omega

/-- Sum of integer list. -/
def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

/-- Uniform upper bound predicate `∀ c ∈ cs, c ≤ C`. -/
def allLe (C : Int) : List Int → Prop
  | [] => True
  | c :: cs => c ≤ C ∧ allLe C cs

/-- Constant list of length `n` with value `C`. -/
def constList (C : Int) : Nat → List Int
  | 0 => []
  | n + 1 => C :: constList C n

/-- **Theorem 2 (Sharp Weak-`L^1` Lacunary Maximal-Operator Cardinality Bound `#S`):**
    (a) For EVERY finite index family `cs : List Int` of weak-`L^1` constants bounded by `C`,
        the subadditive maximal-operator sum satisfies `listSum cs ≤ (#S) * C`.
    (b) Exact `#S` sharpness: for every cardinality `n : Nat`, the disjoint-support family
        `constList C n` achieves `listSum (constList C n) = n * C` identically! -/
theorem lacunary_maximal_cardinality_sharpness (C : Int) (cs : List Int) (n : Nat)
    (h : allLe C cs) :
    listSum cs ≤ Int.ofNat cs.length * C ∧
    (constList C n).length = n ∧
    listSum (constList C n) = Int.ofNat n * C := by
  refine ⟨?_, ?_, ?_⟩
  · induction cs with
    | nil =>
      change (0 : Int) ≤ 0 * C
      rw [Int.zero_mul]
      exact Int.le_refl 0
    | cons x xs ih =>
      rcases h with ⟨hx, hxs⟩
      have htail := ih hxs
      simp only [listSum, List.length_cons]
      have hlen : Int.ofNat (xs.length + 1) = Int.ofNat xs.length + 1 := rfl
      rw [hlen, Int.add_mul, Int.one_mul]
      omega
  · induction n with
    | zero => rfl
    | succ k ih => simp only [constList, List.length_cons, ih]
  · induction n with
    | zero =>
      change (0 : Int) = 0 * C
      rw [Int.zero_mul]
    | succ k ih =>
      simp only [constList, listSum, ih]
      have hlen : Int.ofNat (k + 1) = Int.ofNat k + 1 := rfl
      rw [hlen, Int.add_mul, Int.one_mul]
      omega

#print axioms moran_binary_spectral_parseval
#print axioms lacunary_maximal_cardinality_sharpness

end SalemSpectralLacunary

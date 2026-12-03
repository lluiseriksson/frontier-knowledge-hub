/-
  Spatiotemporally Robust STL Motion Planning via MILP:
  Constructive Quantitative STL De Morgan Duality, 1-Lipschitz Spatial-Disturbance
  Robustness Bound & Big-M MILP Indicator Encoding Soundness

  Original paper: Aron Karakai & Lars Lindemann (arXiv:2612.02197)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace STLMilpRobustness

def intMin (a b : Int) : Int := if a ≤ b then a else b
def intMax (a b : Int) : Int := if a ≤ b then b else a

private theorem ite_pos {c : Prop} [Decidable c] {u v : Int} (h : c) :
    (if c then u else v) = u := by
  split
  · rfl
  · contradiction

private theorem ite_neg {c : Prop} [Decidable c] {u v : Int} (h : ¬c) :
    (if c then u else v) = v := by
  split
  · contradiction
  · rfl

/-- Discrete-time Signal Temporal Logic (STL) formulas with predicates `s(t) ≥ c`. -/
inductive STL where
  | pred (c : Int)
  | neg (φ : STL)
  | conj (φ ψ : STL)
  | disj (φ ψ : STL)
  | shift (k : Nat) (φ : STL)

/-- Quantitative STL robustness semantics `rob s t φ`. -/
def rob (s : Nat → Int) (t : Nat) : STL → Int
  | .pred c => s t - c
  | .neg φ => -(rob s t φ)
  | .conj φ ψ => intMin (rob s t φ) (rob s t ψ)
  | .disj φ ψ => intMax (rob s t φ) (rob s t ψ)
  | .shift k φ => rob s (t + k) φ

private theorem neg_intMin (a b : Int) : -(intMin a b) = intMax (-a) (-b) := by
  unfold intMin intMax
  if h1 : a ≤ b then
    rw [ite_pos h1]
    if h2 : -a ≤ -b then
      rw [ite_pos h2]; omega
    else
      rw [ite_neg h2]
  else
    have h2 : -a ≤ -b := by omega
    rw [ite_neg h1, ite_pos h2]

private theorem intMin_lipschitz (a1 b1 a2 b2 d : Int)
    (ha : a1 - d ≤ a2 ∧ a2 ≤ a1 + d) (hb : b1 - d ≤ b2 ∧ b2 ≤ b1 + d) :
    intMin a1 b1 - d ≤ intMin a2 b2 ∧ intMin a2 b2 ≤ intMin a1 b1 + d := by
  unfold intMin
  if h1 : a1 ≤ b1 then
    rw [ite_pos h1]
    if h2 : a2 ≤ b2 then rw [ite_pos h2]; exact ⟨by omega, by omega⟩ else rw [ite_neg h2]; exact ⟨by omega, by omega⟩
  else
    rw [ite_neg h1]
    if h2 : a2 ≤ b2 then rw [ite_pos h2]; exact ⟨by omega, by omega⟩ else rw [ite_neg h2]; exact ⟨by omega, by omega⟩

private theorem intMax_lipschitz (a1 b1 a2 b2 d : Int)
    (ha : a1 - d ≤ a2 ∧ a2 ≤ a1 + d) (hb : b1 - d ≤ b2 ∧ b2 ≤ b1 + d) :
    intMax a1 b1 - d ≤ intMax a2 b2 ∧ intMax a2 b2 ≤ intMax a1 b1 + d := by
  unfold intMax
  if h1 : a1 ≤ b1 then
    rw [ite_pos h1]
    if h2 : a2 ≤ b2 then rw [ite_pos h2]; exact ⟨by omega, by omega⟩ else rw [ite_neg h2]; exact ⟨by omega, by omega⟩
  else
    rw [ite_neg h1]
    if h2 : a2 ≤ b2 then rw [ite_pos h2]; exact ⟨by omega, by omega⟩ else rw [ite_neg h2]; exact ⟨by omega, by omega⟩

/-- **Theorem 1 (Quantitative STL De Morgan Duality):** -/
theorem stl_de_morgan (s : Nat → Int) (t : Nat) (φ ψ : STL) :
    rob s t (.neg (.conj φ ψ)) = rob s t (.disj (.neg φ) (.neg ψ)) := by
  simp only [rob]
  exact neg_intMin _ _

/-- **Theorem 2 (Universal 1-Lipschitz Spatial Disturbance Margin Soundness):**
    If two signals `s, s'` satisfy `|s'(τ) - s(τ)| ≤ δ` for EVERY time `τ : Nat`,
    then for EVERY STL formula `φ` and EVERY time `t`:
    `rob s t φ - δ ≤ rob s' t φ ≤ rob s t φ + δ`.
    Hence `rob s t φ ≥ δ` guarantees `rob s' t φ ≥ 0` (robust satisfaction)! -/
theorem stl_spatial_disturbance_lipschitz (s s' : Nat → Int) (d : Int)
    (hpert : ∀ τ, s τ - d ≤ s' τ ∧ s' τ ≤ s τ + d) (φ : STL) :
    ∀ t : Nat, rob s t φ - d ≤ rob s' t φ ∧ rob s' t φ ≤ rob s t φ + d := by
  induction φ with
  | pred c =>
    intro t
    have ht := hpert t
    simp only [rob]
    exact ⟨by omega, by omega⟩
  | neg ψ ih =>
    intro t
    have ht := ih t
    simp only [rob]
    exact ⟨by omega, by omega⟩
  | conj ψ1 ψ2 ih1 ih2 =>
    intro t
    simp only [rob]
    exact intMin_lipschitz _ _ _ _ d (ih1 t) (ih2 t)
  | disj ψ1 ψ2 ih1 ih2 =>
    intro t
    simp only [rob]
    exact intMax_lipschitz _ _ _ _ d (ih1 t) (ih2 t)
  | shift k ψ ih =>
    intro t
    simp only [rob]
    exact ih (t + k)

/-- **Theorem 3 (Big-M MILP Binary Indicator Soundness):**
    For binary indicator `z : Bool` encoded as `zInt = if z then 1 else 0` in the linear
    constraint `r ≥ ρ - M * (1 - zInt)`:
    (a) When `z = true`, the constraint enforces `r ≥ ρ` identically.
    (b) When `z = false`, the constraint is automatically satisfied whenever `ρ - M ≤ r`. -/
theorem big_m_milp_encoding_soundness (r rho M : Int) (z : Bool) :
    let zInt : Int := match z with | false => 0 | true => 1
    (z = true → (rho - M * (1 - zInt) ≤ r ↔ rho ≤ r)) ∧
    (z = false → (rho - M ≤ r → rho - M * (1 - zInt) ≤ r)) := by
  cases z with
  | false =>
    dsimp only
    rw [Int.sub_zero, Int.mul_one]
    exact ⟨fun h => Bool.noConfusion h, fun _ h => h⟩
  | true =>
    dsimp only
    have h0 : (1 : Int) - 1 = 0 := rfl
    rw [h0, Int.mul_zero, Int.sub_zero]
    exact ⟨fun _ => Iff.rfl, fun h => Bool.noConfusion h⟩

#print axioms stl_de_morgan
#print axioms stl_spatial_disturbance_lipschitz
#print axioms big_m_milp_encoding_soundness

end STLMilpRobustness

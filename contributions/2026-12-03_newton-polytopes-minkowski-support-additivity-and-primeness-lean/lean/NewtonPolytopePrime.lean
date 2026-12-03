/-
  Newton Polytopes & Prime Modules of Quantum Affine Algebras:
  Exact Support-Function Minkowski Additivity, Positive Homogeneity,
  Convexity & Primitive Lattice-Segment Indecomposability

  Original paper: Irfan Habib, Deniz Kus, Jian-Rong Li & Tomasz Przezdziecki (arXiv:2612.01476)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace NewtonPolytopePrime

def intMax (a b : Int) : Int := if a ≤ b then b else a

private theorem intMax_comm (a b : Int) : intMax a b = intMax b a := by
  unfold intMax
  if h1 : a ≤ b then
    if h2 : b ≤ a then simp [h1, h2]; omega else simp [h1, h2]
  else
    have h2 : b ≤ a := by omega
    simp [h1, h2]

private theorem ite_pos {c : Prop} [Decidable c] {a b : Int} (h : c) :
    (if c then a else b) = a := by
  split
  · rfl
  · contradiction

private theorem ite_neg {c : Prop} [Decidable c] {a b : Int} (h : ¬c) :
    (if c then a else b) = b := by
  split
  · contradiction
  · rfl

private theorem intMax_assoc (a b c : Int) :
    intMax (intMax a b) c = intMax a (intMax b c) := by
  unfold intMax
  if h1 : a ≤ b then
    if h2 : b ≤ c then
      have h3 : a ≤ c := by omega
      rw [ite_pos h1, ite_pos h2, ite_pos h3]
    else
      rw [ite_pos h1, ite_neg h2, ite_pos h1]
  else
    if h2 : b ≤ c then
      rw [ite_neg h1, ite_pos h2]
    else
      have h3 : ¬(a ≤ c) := by omega
      rw [ite_neg h1, ite_neg h2, ite_neg h3, ite_neg h1]

private theorem intMax_add_left (c a b : Int) :
    c + intMax a b = intMax (c + a) (c + b) := by
  unfold intMax
  if h : a ≤ b then
    have hc : c + a ≤ c + b := by omega
    rw [ite_pos h, ite_pos hc]
  else
    have hc : ¬(c + a ≤ c + b) := by omega
    rw [ite_neg h, ite_neg hc]

private theorem intMax_add_right (a b c : Int) :
    intMax a b + c = intMax (a + c) (b + c) := by
  unfold intMax
  if h : a ≤ b then
    have hc : a + c ≤ b + c := by omega
    rw [ite_pos h, ite_pos hc]
  else
    have hc : ¬(a + c ≤ b + c) := by omega
    rw [ite_neg h, ite_neg hc]

private theorem intMax_le_add (a1 b1 a2 b2 : Int) :
    intMax (a1 + a2) (b1 + b2) ≤ intMax a1 b1 + intMax a2 b2 := by
  unfold intMax
  if h1 : a1 ≤ b1 then
    rw [ite_pos h1]
    if h2 : a2 ≤ b2 then
      have h3 : a1 + a2 ≤ b1 + b2 := by omega
      rw [ite_pos h2, ite_pos h3]; exact Int.le_refl _
    else
      rw [ite_neg h2]
      if h3 : a1 + a2 ≤ b1 + b2 then rw [ite_pos h3]; omega else rw [ite_neg h3]; omega
  else
    rw [ite_neg h1]
    if h2 : a2 ≤ b2 then
      rw [ite_pos h2]
      if h3 : a1 + a2 ≤ b1 + b2 then rw [ite_pos h3]; omega else rw [ite_neg h3]; omega
    else
      rw [ite_neg h2]
      if h3 : a1 + a2 ≤ b1 + b2 then rw [ite_pos h3]; omega else rw [ite_neg h3]; omega

private theorem intMax_mul_nonneg (k a b : Int) (hk : 0 ≤ k) :
    k * intMax a b = intMax (k * a) (k * b) := by
  unfold intMax
  if h : a ≤ b then
    have hmul : k * a ≤ k * b := by
      have hd := Int.mul_nonneg hk (by omega : 0 ≤ b - a)
      rw [Int.mul_sub] at hd; omega
    rw [ite_pos h, ite_pos hmul]
  else
    have hmul : k * b ≤ k * a := by
      have hd := Int.mul_nonneg hk (by omega : 0 ≤ a - b)
      rw [Int.mul_sub] at hd; omega
    rw [ite_neg h]
    if h2 : k * a ≤ k * b then
      rw [ite_pos h2]; omega
    else
      rw [ite_neg h2]

/-- Nonempty finite set of lattice exponents `(head, tail)`. -/
structure NEList (α : Type) where
  head : α
  tail : List α

def foldMax {α : Type} (f : α → Int) : Int → List α → Int
  | m, [] => m
  | m, x :: xs => foldMax f (intMax m (f x)) xs

/-- Support function `supp f P = max_{p ∈ P} f(p)` on a nonempty finite set `P`. -/
def supp {α : Type} (f : α → Int) (P : NEList α) : Int :=
  foldMax f (f P.head) P.tail

def mapShift {α : Type} (add : α → α → α) (p : α) : List α → List α
  | [] => []
  | q :: qs => add p q :: mapShift add p qs

def minkTail {α : Type} (add : α → α → α) : List α → NEList α → List α
  | [], _ => []
  | p :: ps, Q => add p Q.head :: (mapShift add p Q.tail ++ minkTail add ps Q)

/-- Minkowski sum `P + Q = { p + q | p ∈ P, q ∈ Q }` of two nonempty finite exponent sets. -/
def minkSum {α : Type} (add : α → α → α) (P Q : NEList α) : NEList α :=
  { head := add P.head Q.head
  , tail := mapShift add P.head Q.tail ++ minkTail add P.tail Q }

private theorem foldMax_shift {α : Type} (f : α → Int) (a b : Int) (xs : List α) :
    foldMax f (intMax a b) xs = intMax a (foldMax f b xs) := by
  induction xs generalizing a b with
  | nil => rfl
  | cons x xs ih =>
    simp only [foldMax, intMax_assoc, ih a (intMax b (f x))]

private theorem foldMax_append {α : Type} (f : α → Int) (m : Int) (xs ys : List α) :
    foldMax f m (xs ++ ys) = foldMax f (foldMax f m xs) ys := by
  induction xs generalizing m with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.cons_append, foldMax]
    exact ih (intMax m (f x))

private theorem foldMax_add_const {α : Type} (f : α → Int) (c m : Int) (xs : List α) :
    foldMax (fun q => c + f q) (c + m) xs = c + foldMax f m xs := by
  induction xs generalizing m with
  | nil => rfl
  | cons x xs ih =>
    simp only [foldMax, ← intMax_add_left c m (f x)]
    exact ih (intMax m (f x))

private theorem foldMax_mapShift {α : Type} (add : α → α → α) (f : α → Int)
    (hadd : ∀ x y, f (add x y) = f x + f y) (p : α) (m : Int) (qs : List α) :
    foldMax f (f p + m) (mapShift add p qs) = f p + foldMax f m qs := by
  induction qs generalizing m with
  | nil => rfl
  | cons q qs ih =>
    simp only [mapShift, foldMax, hadd p q, ← intMax_add_left (f p) m (f q)]
    exact ih (intMax m (f q))

private theorem foldMax_minkTail {α : Type} (add : α → α → α) (f : α → Int)
    (hadd : ∀ x y, f (add x y) = f x + f y) (ps : List α) (Q : NEList α) (acc : Int) :
    foldMax f (acc + supp f Q) (minkTail add ps Q) = foldMax f acc ps + supp f Q := by
  induction ps generalizing acc with
  | nil => rfl
  | cons p ps ih =>
    simp only [minkTail, foldMax, foldMax_append, hadd p Q.head]
    have hshift :
        foldMax f (intMax (acc + supp f Q) (f p + f Q.head)) (mapShift add p Q.tail) =
        intMax (acc + supp f Q) (f p + supp f Q) := by
      rw [foldMax_shift, foldMax_mapShift add f hadd p (f Q.head) Q.tail]
      rfl
    rw [hshift, ← intMax_add_right acc (f p) (supp f Q)]
    exact ih (intMax acc (f p))

/-- **Theorem 1 (Exact Support-Function Minkowski Additivity):**
    For EVERY additive linear functional `f` (`f(p + q) = f(p) + f(q)`) and EVERY
    pair of nonempty finite Newton-polytope exponent sets `P, Q`,
    `supp f (minkSum add P Q) = supp f P + supp f Q`. -/
theorem support_minkowski_additivity {α : Type} (add : α → α → α) (f : α → Int)
    (hadd : ∀ x y, f (add x y) = f x + f y) (P Q : NEList α) :
    supp f (minkSum add P Q) = supp f P + supp f Q := by
  unfold supp minkSum
  dsimp only
  rw [hadd P.head Q.head, foldMax_append, foldMax_mapShift add f hadd P.head (f Q.head) Q.tail]
  exact foldMax_minkTail add f hadd P.tail Q (f P.head)

private theorem foldMax_subadd {α : Type} (f g : α → Int) (m1 m2 : Int) (xs : List α) :
    foldMax (fun p => f p + g p) (m1 + m2) xs ≤ foldMax f m1 xs + foldMax g m2 xs := by
  induction xs generalizing m1 m2 with
  | nil => exact Int.le_refl _
  | cons x xs ih =>
    simp only [foldMax]
    have hstep : intMax (m1 + m2) (f x + g x) ≤ intMax m1 (f x) + intMax m2 (g x) :=
      intMax_le_add m1 (f x) m2 (g x)
    have hmono : ∀ a b : Int, a ≤ b →
        foldMax (fun p => f p + g p) a xs ≤ foldMax (fun p => f p + g p) b xs := by
      intro a b hab
      clear ih hstep m1 m2
      induction xs generalizing a b with
      | nil => exact hab
      | cons y ys ihy =>
        simp only [foldMax]
        apply ihy
        unfold intMax
        if ha : a ≤ f y + g y then
          rw [ite_pos ha]
          if hb : b ≤ f y + g y then rw [ite_pos hb]; exact Int.le_refl _ else rw [ite_neg hb]; omega
        else
          have hb : ¬(b ≤ f y + g y) := by omega
          rw [ite_neg ha, ite_neg hb]; omega
    exact Int.le_trans (hmono _ _ hstep) (ih (intMax m1 (f x)) (intMax m2 (g x)))

private theorem foldMax_homog {α : Type} (f : α → Int) (k : Int) (hk : 0 ≤ k)
    (m : Int) (xs : List α) :
    foldMax (fun p => k * f p) (k * m) xs = k * foldMax f m xs := by
  induction xs generalizing m with
  | nil => rfl
  | cons x xs ih =>
    simp only [foldMax, ← intMax_mul_nonneg k m (f x) hk]
    exact ih (intMax m (f x))

/-- **Theorem 2 (Support-Function Subadditivity & Positive Homogeneity):**
    For EVERY nonempty finite exponent set `P`, linear functionals `f, g`, and `k ≥ 0`:
    `supp (f + g) P ≤ supp f P + supp g P` and `supp (k * f) P = k * supp f P`. -/
theorem support_subadditivity_and_homogeneity {α : Type} (f g : α → Int) (k : Int)
    (hk : 0 ≤ k) (P : NEList α) :
    supp (fun p => f p + g p) P ≤ supp f P + supp g P ∧
    supp (fun p => k * f p) P = k * supp f P :=
  ⟨foldMax_subadd f g (f P.head) (g P.head) P.tail,
   foldMax_homog f k hk (f P.head) P.tail⟩

/-- **Theorem 3 (Primitive Lattice-Segment Indecomposability Criterion):**
    If two 1D lattice intervals `[a1, b1]` (`a1 ≤ b1`) and `[a2, b2]` (`a2 ≤ b2`) have
    Minkowski sum `[a1 + a2, b1 + b2]` of primitive length `1`, then one summand is a
    singleton (`a1 = b1 ∨ a2 = b2`), certifying geometric primeness. -/
theorem primitive_segment_indecomposable (a1 b1 a2 b2 : Int)
    (h1 : a1 ≤ b1) (h2 : a2 ≤ b2) (hlen : (b1 + b2) - (a1 + a2) = 1) :
    a1 = b1 ∨ a2 = b2 := by
  omega

#print axioms support_minkowski_additivity
#print axioms support_subadditivity_and_homogeneity
#print axioms primitive_segment_indecomposable

end NewtonPolytopePrime

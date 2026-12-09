/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11016
  Ahmetaj et al. — Stratified Shapes and Rules Kleene LFP Minimality
  (20 theorems, Init-only).
-/

namespace ShapesRulesStratifiedLfp

def iterF (f : Int -> Int) : Nat -> Int -> Int
  | 0, x => x
  | k + 1, x => f (iterF f k x)

def isMono (f : Int -> Int) : Prop :=
  forall a b : Int, a <= b -> f a <= f b

theorem iterF_zero (f : Int -> Int) (x : Int) : iterF f 0 x = x := rfl

theorem iterF_succ (f : Int -> Int) (k : Nat) (x : Int) :
    iterF f (k + 1) x = f (iterF f k x) := rfl

theorem iterF_one (f : Int -> Int) (x : Int) : iterF f 1 x = f x := rfl

theorem iterF_two (f : Int -> Int) (x : Int) : iterF f 2 x = f (f x) := rfl

theorem iterF_add (f : Int -> Int) (a b : Nat) (x : Int) :
    iterF f (a + b) x = iterF f a (iterF f b x) := by
  induction a with
  | zero => rw [Nat.zero_add]; rfl
  | succ k ih => rw [Nat.succ_add, iterF_succ, ih, iterF_succ]

theorem iterF_mono {f : Int -> Int} (hf : isMono f) (k : Nat) {a b : Int} (hab : a <= b) :
    iterF f k a <= iterF f k b := by
  induction k with
  | zero => exact hab
  | succ m ih => exact hf (iterF f m a) (iterF f m b) ih

theorem iterF_comp_step {f : Int -> Int} (k : Nat) (x : Int) :
    iterF f (k + 1) x = iterF f k (f x) := by
  rw [iterF_add f k 1 x, iterF_one]

theorem iterF_fixpoint {f : Int -> Int} {p : Int} (hp : f p = p) (k : Nat) :
    iterF f k p = p := by
  induction k with
  | zero => rfl
  | succ m ih => rw [iterF_succ, ih, hp]

theorem iterF_prefix_bound {f : Int -> Int} (hf : isMono f) {p : Int} (hp : f p <= p) (k : Nat) :
    iterF f k p <= p := by
  induction k with
  | zero => exact Int.le_refl p
  | succ m ih =>
    rw [iterF_succ]
    exact Int.le_trans (hf (iterF f m p) p ih) hp

theorem kleene_le_prefix {f : Int -> Int} (hf : isMono f) {x p : Int}
    (hx : x <= p) (hp : f p <= p) (k : Nat) : iterF f k x <= p :=
  Int.le_trans (iterF_mono hf k hx) (iterF_prefix_bound hf hp k)

theorem kleene_le_fixpoint {f : Int -> Int} (hf : isMono f) {x p : Int}
    (hx : x <= p) (hp : f p = p) (k : Nat) : iterF f k x <= p := by
  apply kleene_le_prefix hf hx _ k
  rw [hp]
  exact Int.le_refl p

theorem kleene_ascending_step {f : Int -> Int} (hf : isMono f) {x : Int}
    (hx : x <= f x) (k : Nat) : iterF f k x <= iterF f (k + 1) x := by
  induction k with
  | zero => exact hx
  | succ m ih => exact hf (iterF f m x) (iterF f (m + 1) x) ih

theorem kleene_ge_base {f : Int -> Int} (hf : isMono f) {x : Int}
    (hx : x <= f x) (k : Nat) : x <= iterF f k x := by
  induction k with
  | zero => exact Int.le_refl x
  | succ m ih => exact Int.le_trans ih (kleene_ascending_step hf hx m)

theorem kleene_ascending_mono {f : Int -> Int} (hf : isMono f) {x : Int}
    (hx : x <= f x) (j k : Nat) (hjk : j <= k) : iterF f j x <= iterF f k x := by
  induction hjk with
  | refl => exact Int.le_refl (iterF f j x)
  | @step m _hm ih => exact Int.le_trans ih (kleene_ascending_step hf hx m)

theorem dual_mono_comp {f g : Int -> Int} (hf : isMono f) (hg : isMono g) :
    isMono (fun y => g (f y)) := by
  intro a b hab
  exact hg (f a) (f b) (hf a b hab)

theorem strata_add_upper {f g : Int -> Int} (hf : isMono f) (hg : isMono g)
    {x p : Int} (hx : x <= p) (hfp : f p <= p) (hgp : g p <= p) (k : Nat) :
    iterF (fun y => g (f y)) k x <= p := by
  apply kleene_le_prefix (dual_mono_comp hf hg) hx _ k
  exact Int.le_trans (hg (f p) p hfp) hgp

theorem id_isMono : isMono (fun y => y) := fun _ _ h => h

theorem iterF_id (k : Nat) (x : Int) : iterF (fun y => y) k x = x :=
  iterF_fixpoint rfl k

theorem add_const_isMono (c : Int) : isMono (fun y => y + c) := by
  intro a b hab
  exact Int.add_le_add_right hab c

theorem iterF_add_const_nonneg {c x : Int} (hc : 0 <= c) (k : Nat) :
    x <= iterF (fun y => y + c) k x := by
  apply kleene_ge_base (add_const_isMono c) _ k
  have h := Int.add_le_add_left hc x
  rw [Int.add_zero] at h
  exact h

end ShapesRulesStratifiedLfp

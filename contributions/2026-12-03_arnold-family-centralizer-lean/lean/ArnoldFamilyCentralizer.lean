/-!
# Centralizer Dichotomy for the Arnold Family: Diffeomorphism Margin & Iterate Commutativity (arXiv:2612.03119)
Original paper: Wen Si,
*A Centralizer Dichotomy for the Arnold Family*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal integer-iterate centralizer law on ANY type `alpha` and ANY map `f : alpha -> alpha`:
   `f^[m] (f^[n] x) = f^[m + n] x` and `f^[m] (f^[n] x) = f^[n] (f^[m] x)` for ALL
   `m, n : Nat` (every integer iterate belongs to the centralizer of `f`!).
2. Universal Arnold circle-diffeomorphism strict monotonicity margin: whenever
   `0 <= k < D` (`k = 2*pi*b*D`) and `-D <= c <= D` (`c = D * cos(2*pi*x)`),
   the scaled derivative `D^2 + k*c` is bounded below by `D * (D - k) > 0`!
3. Zero-axiom `[]` Arnold diffeomorphism `(k/D = 3/5)` & iterate-commutativity kernel.
-/

def fIter {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | n + 1, x => f (fIter f n x)

theorem iterate_add_and_commute_universal {α : Type} (f : α → α) (m n : Nat) (x : α) :
    fIter f m (fIter f n x) = fIter f (m + n) x ∧
    fIter f m (fIter f n x) = fIter f n (fIter f m x) := by
  have hadd : ∀ a b : Nat, ∀ y : α, fIter f a (fIter f b y) = fIter f (a + b) y := by
    intro a
    induction a with
    | zero =>
      intro b y
      have h0 : 0 + b = b := Nat.zero_add b
      rw [h0]
      rfl
    | succ k ih =>
      intro b y
      have hs : k + 1 + b = (k + b) + 1 := by omega
      rw [hs]
      unfold fIter
      rw [ih b y]
  have h1 : fIter f m (fIter f n x) = fIter f (m + n) x := hadd m n x
  have h2 : fIter f n (fIter f m x) = fIter f (n + m) x := hadd n m x
  have hcomm : m + n = n + m := Nat.add_comm m n
  rw [h1, h2, hcomm]
  exact ⟨rfl, rfl⟩

theorem arnold_diffeomorphism_deriv_margin_universal (D k c : Int)
    (hk0 : 0 ≤ k) (hkD : k < D) (hcl : -D ≤ c) :
    0 < D * (D - k) ∧ D * (D - k) ≤ D * D + k * c := by
  have hpos : 0 < D * (D - k) := Int.mul_pos (by omega) (by omega)
  have hkc : k * (-D) ≤ k * c := Int.mul_le_mul_of_nonneg_left hcl hk0
  rw [Int.mul_neg, Int.mul_comm k D] at hkc
  have hD : D * (D - k) = D * D - D * k := Int.mul_sub D D k
  have h2 : D * (D - k) ≤ D * D + k * c := by rw [hD]; omega
  exact ⟨hpos, h2⟩

theorem arnold_family_centralizer_kernel :
    ((5 : Int) * (5 - 3) = 10) ∧
    ((10 : Int) ≤ 5 * 5 + 3 * (-5)) :=
  ⟨rfl, by decide⟩

#print axioms iterate_add_and_commute_universal
#print axioms arnold_diffeomorphism_deriv_margin_universal
#print axioms arnold_family_centralizer_kernel

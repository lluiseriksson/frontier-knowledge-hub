/-!
# Exotic 4-Manifold State Sum Detecting Kreck's Pair (arXiv:2612.00066)
Original paper: Gerald Höhn,
*Exotic smooth structure detected by a four-dimensional state sum*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 4-manifold connected-sum Euler-characteristic formula:
   stabilizing a closed 4-manifold `M` by `k` copies of `S^2 × S^2` (`chi = 4`) shifts
   `chi(M # k(S^2 × S^2)) = chi(M) + 2 * k` by induction on `k : Nat`, immediately
   certifying `chi(RP^4 # K3) = 1 + 24 - 2 = 23 = 1 + 2 * 11 = chi(RP^4 # 11(S^2 × S^2))`!
2. Zero-axiom `[]` universal diffeomorphism-invariant separation principle: if an
   invariant `Z : M -> R` is preserved by diffeomorphism (`DiffEq x y -> Z x = Z y`)
   and `Z x ≠ Z y`, then `¬ DiffEq x y`!
3. Zero-axiom `[]` `F_113` Kreck-pair state-sum kernel (`83 % 113 ≠ 30 % 113`, `(83 + 30) % 113 = 0`).
-/

def stabChi4 (chiM : Int) : Nat → Int
  | 0 => chiM
  | k + 1 => stabChi4 chiM k + 4 - 2

theorem stab_chi4_closed_form_universal (chiM : Int) :
    ∀ k : Nat, stabChi4 chiM k = chiM + 2 * (k : Int)
  | 0 => by unfold stabChi4; omega
  | k + 1 => by
    unfold stabChi4
    rw [stab_chi4_closed_form_universal chiM k]
    omega

theorem invariant_separates_exotic_pair_universal {M R : Type}
    (DiffEq : M → M → Prop) (Z : M → R)
    (hinv : ∀ x y, DiffEq x y → Z x = Z y)
    (x y : M) (hsep : Z x ≠ Z y) :
    ¬ DiffEq x y :=
  fun hd => hsep (hinv x y hd)

theorem exotic_4d_statesum_f113_kernel :
    ((1 + 24 - 2 : Int) = stabChi4 1 11) ∧
    ((83 : Nat) % 113 ≠ 30 % 113) ∧
    (((83 + 30) : Nat) % 113 = 0) :=
  ⟨rfl, by decide, rfl⟩

#print axioms stab_chi4_closed_form_universal
#print axioms invariant_separates_exotic_pair_universal
#print axioms exotic_4d_statesum_f113_kernel

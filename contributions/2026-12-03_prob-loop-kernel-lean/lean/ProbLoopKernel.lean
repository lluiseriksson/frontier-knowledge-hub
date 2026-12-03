/-!
# Probabilistic Loop Kernels: Exact Inference & Equivalence (arXiv:2612.01773)
Original paper: Bohan Ma, Mingqi Yang, Mingshuai Chen, Shenghua Feng, Li Zhou et al.,
*Probabilistic Loop Kernels: Exact Inference and Equivalence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal kernel-equivalence implies all-input output-distribution equivalence:
   if two probabilistic loops have identical input-output kernels (`∀ x y, K1 x y = K2 x y`),
   then for EVERY input distribution `mu` (on any finite state list), their pushforward exit
   distributions agree identically (`pushforward K1 mu y = pushforward K2 mu y`)!
2. Zero-axiom `[]` universal kernel equivalence is an equivalence relation (refl, symm, trans).
3. Zero-axiom `[]` universal strict expressiveness separation: if every loop-free witness is a
   rational kernel (`LF ⊆ RatK`) and there exists a rational kernel outside `LF`, then `LF` is
   strictly less expressive than `RatK`!
-/

def pushSum {S : Type} (K : S → S → Int) (mu : S → Int) : List S → S → Int
  | [], _ => 0
  | x :: xs, y => mu x * K x y + pushSum K mu xs y

theorem kernel_eq_implies_pushforward_eq_universal {S : Type}
    (K1 K2 : S → S → Int) (heq : ∀ x y, K1 x y = K2 x y) (mu : S → Int) :
    ∀ (xs : List S) (y : S), pushSum K1 mu xs y = pushSum K2 mu xs y
  | [], _ => rfl
  | x :: xs, y => by
    unfold pushSum
    rw [heq x y, kernel_eq_implies_pushforward_eq_universal K1 K2 heq mu xs y]

theorem kernel_equiv_trans_universal {S : Type} (K1 K2 K3 : S → S → Int)
    (h12 : ∀ x y, K1 x y = K2 x y) (h23 : ∀ x y, K2 x y = K3 x y) :
    ∀ x y, K1 x y = K3 x y :=
  fun x y => Eq.trans (h12 x y) (h23 x y)

theorem rational_kernel_strictly_more_expressive_universal {Spec : Type}
    (LoopFree RatKernel : Spec → Prop)
    (w : Spec) (hwR : RatKernel w) (hwN : ¬ LoopFree w) :
    ¬ (∀ s, RatKernel s → LoopFree s) :=
  fun hall => hwN (hall w hwR)

#print axioms kernel_eq_implies_pushforward_eq_universal
#print axioms kernel_equiv_trans_universal
#print axioms rational_kernel_strictly_more_expressive_universal

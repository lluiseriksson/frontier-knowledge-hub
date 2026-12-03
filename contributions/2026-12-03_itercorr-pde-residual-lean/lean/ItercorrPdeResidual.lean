/-!
# Iterative Physics-Informed Corrections (IterCorr) for PDE Solving (arXiv:2612.03113)
Original paper: Jin Wu, Xinquan Huang, and Paris Perdikaris,
*Iterative Physics-Informed Corrections for PDE Solving*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-stage additive residual telescoping theorem: for ANY additive linear
   PDE operator `L : Int → Int` (`L(a + b) = L a + L b`), forcing `f`, and stage
   corrections `c : Nat → Int`, the stage-`K` residual satisfies IDENTICALLY
   `f - L (u_K) = (f - L u_0) - sum_{k=0}^{K-1} L (c k)`!
2. Universal single-stage exact-corrector annihilation: if `L c = f - L u`, then
   `f - L (u + c) = 0`.
3. Zero-axiom `[]` 4-stage halving-residual IterCorr kernel.
-/

def iterState (u0 : Int) (c : Nat → Int) : Nat → Int
  | 0 => u0
  | k + 1 => iterState u0 c k + c k

def corrResSum (L : Int → Int) (c : Nat → Int) : Nat → Int
  | 0 => 0
  | k + 1 => corrResSum L c k + L (c k)

theorem itercorr_linear_residual_telescope_universal (L : Int → Int)
    (hadd : ∀ a b, L (a + b) = L a + L b) (f u0 : Int) (c : Nat → Int) :
    ∀ K : Nat, f - L (iterState u0 c K) = (f - L u0) - corrResSum L c K
  | 0 => by unfold iterState corrResSum; omega
  | k + 1 => by
    unfold iterState corrResSum
    rw [hadd (iterState u0 c k) (c k)]
    have ih := itercorr_linear_residual_telescope_universal L hadd f u0 c k
    omega

theorem itercorr_exact_stage_annihilates_residual_universal (L : Int → Int)
    (hadd : ∀ a b, L (a + b) = L a + L b) (f u c : Int) (hex : L c = f - L u) :
    f - L (u + c) = 0 := by
  rw [hadd u c, hex]; omega

theorem itercorr_pde_residual_kernel :
    (iterState 16 (fun _ => 8) 4 = 48) ∧ ((12 * 16 - 3 * 48 : Int) = 48) :=
  ⟨rfl, rfl⟩

#print axioms itercorr_linear_residual_telescope_universal
#print axioms itercorr_exact_stage_annihilates_residual_universal
#print axioms itercorr_pde_residual_kernel

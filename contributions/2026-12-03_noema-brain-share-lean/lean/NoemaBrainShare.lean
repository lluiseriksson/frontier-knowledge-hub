/-!
# Noema Unified Promptable Digital Visual Brain Parameter-Sharing Savings (arXiv:2612.01183)
Original paper: Yanchen Wang, Yunlong Xu, Josh Wilson, Ruohan Zhang, Joy Hsu, Ehsan Adeli,
*Noema: Toward a Digital Visual Brain with One Promptable Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-task parameter-sharing dominance proving 1 shared backbone + `k` lightweight prompts (`pBack + k*pPrompt`) uses strictly fewer parameters than `k` dedicated models (`k*pBack`) whenever `k*pPrompt < (k - 1)*pBack`:
2. Zero-axiom `[]` 3-task visual-brain sharing kernel.
-/

theorem noema_shared_backbone_saves_params (k pBack pPrompt : Nat)
    (hk : 1 ≤ k) (hlight : k * pPrompt < (k - 1) * pBack) :
    pBack + k * pPrompt < k * pBack := by
  have h1 : pBack + (k - 1) * pBack = k * pBack := by
    have h1p : 1 * pBack + (k - 1) * pBack = (1 + (k - 1)) * pBack := (Nat.add_mul 1 (k - 1) pBack).symm
    have hk1 : 1 + (k - 1) = k := by omega
    rw [hk1, Nat.one_mul] at h1p
    exact h1p
  omega

theorem noema_kernel : 1000 + 3 * 1 < 3 * 1000 := by
  decide

#print axioms noema_shared_backbone_saves_params
#print axioms noema_kernel

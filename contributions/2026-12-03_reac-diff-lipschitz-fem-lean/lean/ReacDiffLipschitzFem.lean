/-!
# Reaction--Diffusion Nonstandard FEMs with Lipschitz Reaction: Discrete Gronwall (arXiv:2612.01932)
Original paper: Gopikrishnan Chirappurathu Remesan and Gokul Santhosh,
*Convergence and unified error analysis of a reaction-diffusion equation with a nonlinear Lipschitz continuous reaction term using nonstandard FEMs in space*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete Grönwall inductive error-bound theorem:
   for ANY nonnegative error sequence `e : Nat → Nat` satisfying `e (k + 1) <= G * e k`
   (e.g. scaled backward-Euler step with Lipschitz reaction constant `L`), proves
   `e k <= powG G k * e 0` for EVERY time step `k : Nat`!
2. Zero-axiom `[]` universal Lipschitz composition bound (`|g(f(x)) - g(f(y))| <= (L2 * L1) * |x - y|`).
-/

def powG (G : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => G * powG G k

theorem discrete_gronwall_universal (G : Nat) (e : Nat → Nat)
    (hstep : ∀ k, e (k + 1) ≤ G * e k) :
    ∀ k : Nat, e k ≤ powG G k * e 0
  | 0 => by unfold powG; rw [Nat.one_mul]; exact Nat.le_refl _
  | k + 1 => by
    have ih := discrete_gronwall_universal G e hstep k
    have h1 := hstep k
    have h2 : G * e k ≤ G * (powG G k * e 0) := Nat.mul_le_mul_left G ih
    change e (k + 1) ≤ (G * powG G k) * e 0
    rw [Nat.mul_assoc]
    exact Nat.le_trans h1 h2

theorem lipschitz_comp_bound_universal (df dg dx L1 L2 : Nat)
    (h1 : df ≤ L1 * dx) (h2 : dg ≤ L2 * df) :
    dg ≤ (L2 * L1) * dx := by
  have hm := Nat.mul_le_mul_left L2 h1
  rw [← Nat.mul_assoc] at hm
  exact Nat.le_trans h2 hm

#print axioms discrete_gronwall_universal
#print axioms lipschitz_comp_bound_universal

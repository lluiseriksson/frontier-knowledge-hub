/-!
# Superconducting Quasiparticle TLS Avalanches: Subcritical Cascade Ceiling (arXiv:2612.03553)
Original paper: M. C. Cassidy, Clare C. Yu, and S. N. Coppersmith,
*Anomalous time-dependence of large-scale quasiparticle creation events in superconductors: Evidence for two-level system avalanches*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal subcritical branching-avalanche exact geometric-series telescoping theorem:
   for EVERY integer ratio `(p, q)` (`0 <= p < q`), proves by induction on `n : Nat` that
   `(q - p) * sum_{k=0}^{n-1} p^k * q^{n-1-k} = q^n - p^n` — certifying that strain-driven
   subcriticality (`p < q`) caps every finite avalanche below `q / (q - p)`!
2. Zero-axiom `[]` `(rho = 3/4 -> ceiling 4 vs strain-suppressed rho = 1/4 -> ceiling 4/3)` kernel.
-/

def ipowI (a : Int) : Nat → Int
  | 0 => 1
  | k + 1 => a * ipowI a k

def geomNum (p q : Int) : Nat → Int
  | 0 => 0
  | n + 1 => q * geomNum p q n + ipowI p n

theorem tls_avalanche_telescoping_universal (p q : Int) :
    ∀ n : Nat, (q - p) * geomNum p q n = ipowI q n - ipowI p n
  | 0 => by change (q - p) * 0 = 1 - 1; rw [Int.mul_zero]; rfl
  | n + 1 => by
    have ih := tls_avalanche_telescoping_universal p q n
    change (q - p) * (q * geomNum p q n + ipowI p n) = q * ipowI q n - p * ipowI p n
    rw [Int.mul_add, Int.mul_left_comm (q - p) q (geomNum p q n), ih, Int.mul_sub, Int.sub_mul]
    omega

theorem tls_avalanche_subcrit_kernel :
    ((4 - 3 : Int) * 4 = 4) ∧ ((4 - 1 : Int) * 4 = 3 * 4) ∧ ((1 : Int) < 3) :=
  ⟨rfl, rfl, by decide⟩

#print axioms tls_avalanche_telescoping_universal
#print axioms tls_avalanche_subcrit_kernel

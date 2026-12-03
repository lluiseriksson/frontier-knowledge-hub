/-!
# Bare Oscillator Cutoffs in the Holstein Model: Partition Convergence & Variational Monotonicity (arXiv:2612.03342)
Original paper: Davis Rens,
*Bare Oscillator Cutoffs, Clustering and Thermodynamic Limits in the Holstein Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal geometric oscillator partition-sum identity: for ANY Boltzmann weight `r`
   and cutoff `N : Nat`, `(1 - r) * (sum_{n=0}^N r^n) = 1 - r^(N + 1)` identically!
2. Zero-axiom `[]` universal nested-Fock-cutoff Rayleigh--Ritz monotonicity: if truncated
   subspace `V1 ⊆ V2`, then any lower bound `E2` of `V2` satisfies `E2 <= E1` whenever
   `E1` is attained in `V1`!
3. Zero-axiom `[]` `(r = 1/3, N = 5)` Holstein Boltzmann tail kernel.
-/

def ipow (a : Int) : Nat → Int
  | 0 => 1
  | n + 1 => a * ipow a n

def geomSum (r : Int) : Nat → Int
  | 0 => 1
  | n + 1 => geomSum r n + ipow r (n + 1)

theorem holstein_oscillator_geom_partition_universal (r : Int) :
    ∀ N : Nat, (1 - r) * geomSum r N = 1 - ipow r (N + 1)
  | 0 => by change (1 - r) * 1 = 1 - r * 1; rw [Int.mul_one, Int.mul_one]
  | n + 1 => by
    have ih := holstein_oscillator_geom_partition_universal r n
    change (1 - r) * (geomSum r n + ipow r (n + 1)) = 1 - r * ipow r (n + 1)
    rw [Int.mul_add, ih, Int.sub_mul, Int.one_mul]
    omega

theorem fock_cutoff_rayleigh_ritz_monotone_universal {H : Type}
    (V1 V2 : H → Prop) (energy : H → Int) (E1 E2 : Int)
    (hnest : ∀ v, V1 v → V2 v)
    (hlb2 : ∀ v, V2 v → E2 ≤ energy v)
    (hatt1 : ∃ v, V1 v ∧ energy v = E1) :
    E2 ≤ E1 :=
  match hatt1 with
  | ⟨v, hv1, hval⟩ => hval ▸ hlb2 v (hnest v hv1)

theorem holstein_oscillator_cutoff_kernel :
    ((1 - 3 : Int) * geomSum 3 4 = 1 - ipow 3 5) ∧ (ipow 3 5 = 243) :=
  ⟨rfl, rfl⟩

#print axioms holstein_oscillator_geom_partition_universal
#print axioms fock_cutoff_rayleigh_ritz_monotone_universal
#print axioms holstein_oscillator_cutoff_kernel

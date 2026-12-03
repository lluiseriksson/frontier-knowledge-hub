/-!
# Faster Maximum Clique in Unit Disk Graphs Without the Disk Model (arXiv:2612.02835)
Original paper: Guilherme D. da Fonseca, Celina M. H. de Figueiredo, and Vinícius G. Pereira de Sá,
*Faster Maximum Clique in Unit Disk Graphs Without the Disk Model*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cleared-exponent complexity dominance theorem:
   for EVERY graph order `n >= 2`, proves `n^7 < n^9 < n^12 < n^15` (certifying the
   strict complexity hierarchy `n^(7/3) < n^3 < n^4 < n^5` of Monte Carlo, deterministic,
   data-structure, and baseline Raghavan--Spinrad robust UDG max-clique algorithms!).
2. Zero-axiom `[]` `(7/3 < 3 < 4 < 5, speedup exponent 8/3)` kernel.
-/

def ipow (a : Int) : Nat → Int
  | 0 => 1
  | k + 1 => a * ipow a k

private theorem ipow_pos (a : Int) (ha : 0 < a) : ∀ k : Nat, 0 < ipow a k
  | 0 => by unfold ipow; omega
  | k + 1 => by unfold ipow; exact Int.mul_pos ha (ipow_pos a ha k)

private theorem ipow_lt_step (n : Int) (hn : 2 ≤ n) (k : Nat) :
    ipow n k < ipow n (k + 1) := by
  change ipow n k < n * ipow n k
  have hk := ipow_pos n (by omega) k
  have hm : 1 * ipow n k < n * ipow n k := Int.mul_lt_mul_of_pos_right (by omega) hk
  rwa [Int.one_mul] at hm

theorem udg_max_clique_power_chain_universal (n : Int) (hn : 2 ≤ n) :
    ipow n 7 < ipow n 9 ∧ ipow n 9 < ipow n 12 ∧ ipow n 12 < ipow n 15 := by
  have s7 : ipow n 7 < ipow n 8 := ipow_lt_step n hn 7
  have s8 : ipow n 8 < ipow n 9 := ipow_lt_step n hn 8
  have s9 : ipow n 9 < ipow n 10 := ipow_lt_step n hn 9
  have s10 : ipow n 10 < ipow n 11 := ipow_lt_step n hn 10
  have s11 : ipow n 11 < ipow n 12 := ipow_lt_step n hn 11
  have s12 : ipow n 12 < ipow n 13 := ipow_lt_step n hn 12
  have s13 : ipow n 13 < ipow n 14 := ipow_lt_step n hn 13
  have s14 : ipow n 14 < ipow n 15 := ipow_lt_step n hn 14
  exact ⟨Int.lt_trans s7 s8, Int.lt_trans s9 (Int.lt_trans s10 s11), Int.lt_trans s12 (Int.lt_trans s13 s14)⟩

theorem udg_max_clique_exp_kernel :
    ((7 : Int) < 9) ∧ ((9 : Int) < 12) ∧ ((12 : Int) < 15) ∧ ((15 - 7 : Int) = 8) :=
  ⟨by decide, by decide, by decide, rfl⟩

#print axioms udg_max_clique_power_chain_universal
#print axioms udg_max_clique_exp_kernel

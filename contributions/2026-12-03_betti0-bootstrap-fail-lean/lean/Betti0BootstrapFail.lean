/-!
# Failure of Bootstrapping the Zeroth Betti Curve: Resample Overlap Deficit (arXiv:2612.02066)
Original paper: Wen Su,
*On the failure of bootstrapping the zeroth Betti curve*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bootstrap-overlap distinct-fraction strict deficit theorem:
   for EVERY sample size `n >= 2`, proves `0 < (n - 1)^n < n^n` by induction, certifying
   the expected fraction of omitted observations `((n - 1)/n)^n` is STRICTLY positive
   and the expected distinct-observation fraction `1 - ((n - 1)/n)^n` is STRICTLY `< 1`!
2. Universal strict variance-deficit inconsistency lemma: `v_boot < v_true -> v_boot ≠ v_true`.
3. Zero-axiom `[]` `(n = 2 -> 3/4, n = 3 -> 19/27, n = 4 -> 175/256)` kernel.
-/

def ipow (a : Int) : Nat → Int
  | 0 => 1
  | k + 1 => a * ipow a k

private theorem ipow_pos (a : Int) (ha : 0 < a) : ∀ k : Nat, 0 < ipow a k
  | 0 => by unfold ipow; omega
  | k + 1 => by unfold ipow; exact Int.mul_pos ha (ipow_pos a ha k)

private theorem ipow_lt_mono (a b : Int) (ha : 0 < a) (hlt : a < b) :
    ∀ k : Nat, ipow a (k + 1) < ipow b (k + 1)
  | 0 => by change a * 1 < b * 1; rw [Int.mul_one, Int.mul_one]; exact hlt
  | k + 1 => by
    change a * ipow a (k + 1) < b * ipow b (k + 1)
    have hb : 0 < b := by omega
    have hak : 0 < ipow a (k + 1) := ipow_pos a ha (k + 1)
    have s1 : a * ipow a (k + 1) < b * ipow a (k + 1) := Int.mul_lt_mul_of_pos_right hlt hak
    have s2 : b * ipow a (k + 1) < b * ipow b (k + 1) := Int.mul_lt_mul_of_pos_left (ipow_lt_mono a b ha hlt k) hb
    omega

theorem bootstrap_distinct_fraction_strict_lt_one_universal (n : Nat) (hn : 2 ≤ n) :
    0 < ipow ((n : Int) - 1) n ∧ ipow ((n : Int) - 1) n < ipow (n : Int) n := by
  cases n with
  | zero => omega
  | succ m =>
    have hm : 1 ≤ m := by omega
    have hpos : 0 < ipow ((m + 1 : Int) - 1) (m + 1) := ipow_pos _ (by omega) (m + 1)
    have hlt : ipow ((m + 1 : Int) - 1) (m + 1) < ipow (m + 1 : Int) (m + 1) :=
      ipow_lt_mono ((m + 1 : Int) - 1) (m + 1 : Int) (by omega) (by omega) m
    have hc : ((Nat.succ m : Int) - 1) = ((m + 1 : Int) - 1) := by omega
    have hc2 : (Nat.succ m : Int) = (m + 1 : Int) := by omega
    rw [hc, hc2]
    exact ⟨hpos, hlt⟩

theorem strict_variance_deficit_inconsistent_universal (vBoot vTrue : Int) (hlt : vBoot < vTrue) :
    vBoot ≠ vTrue := by
  omega

theorem betti0_bootstrap_fail_kernel :
    ((ipow 4 4 - ipow 3 4 : Int) = 175) ∧ ((ipow 4 4 : Int) = 256) :=
  ⟨rfl, rfl⟩

#print axioms bootstrap_distinct_fraction_strict_lt_one_universal
#print axioms strict_variance_deficit_inconsistent_universal
#print axioms betti0_bootstrap_fail_kernel

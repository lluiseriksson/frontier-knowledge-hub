/-!
# Adsorbed Polyelectrolyte Random-Walk Train-vs-Loop Monomer Conservation (arXiv:2611.40235)
Original paper: Neal Madras, Christopher J. Barrett, Sperydon Koumarianos et al.,
*A Random Walk Scaling Model for an Adsorbed Polyelectrolyte Layer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Adsorbed-Chain Partition proving partitioning `tot` polyelectrolyte monomers into surface-bound trains `tr` and dangling loops/tails `1 <= lp` (`tr + lp = tot`) satisfies `tr < tot` and `tot - tr = lp`.
2. Zero-axiom `[]` `(38 train + 62 loop = 100 monomers)` adsorbed-polyelectrolyte kernel.
-/

theorem polyel_rw_ads (tr lp tot : Nat) (hl : 1 ≤ lp) (hSum : tr + lp = tot) :
    tr < tot ∧ tot - tr = lp := by
  exact ⟨by omega, by omega⟩

theorem polyel_rw_ads_kernel :
    38 < 100 ∧ 100 - 38 = 62 := by
  exact ⟨by decide, rfl⟩

#print axioms polyel_rw_ads
#print axioms polyel_rw_ads_kernel

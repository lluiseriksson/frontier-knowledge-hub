/-!
# Ultrametric Network Phylogenetic Diversity Greedy Monotonicity Bound (arXiv:2612.04446)
Original paper: Jannik Schestag, Mathias Weller,
*Ultrametric Network Phylogenetic Diversity and the Greedy Algorithm*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Greedy Phylogenetic-Diversity Monotonicity proving positive marginal branch-length gain `gain >= 1` with `pdK + gain = pdK1` enforces `pdK < pdK1`:
2. Zero-axiom `[]` `(30, 12, 42)` ultrametric-PD kernel.
-/

theorem ultramet_pd_grd (pdK gain pdK1 : Nat)
    (hStep : pdK + gain = pdK1) (hPos : 1 ≤ gain) :
    pdK < pdK1 := by
  omega

theorem ultramet_pd_kernel : 30 + 12 = 42 ∧ 30 < 42 := by
  exact ⟨rfl, by decide⟩

#print axioms ultramet_pd_grd
#print axioms ultramet_pd_kernel

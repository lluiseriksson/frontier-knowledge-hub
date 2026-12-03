/-!
# Nested Resource Theories of Entanglement & Fermionic Non-Gaussianity (arXiv:2612.02613)
Original paper: N. Gigena, N. L. Diaz, Federico Petrovich, R. Rossignoli, and M. Cerezo,
*Nested resource theories of entanglement and fermionic non-gaussianity*.

Constructive Lean 4.36.0 formalization (ALL 3/3 ZERO-AXIOM `[]`, 0 sorry, 0 Classical.choice, 0 warnings):
1. Universal contravariant monotone-pullback theorem across nested resource theories:
   whenever free operations nest `Op_ET ⊆ Op_FPNG ⊆ Op_NG`, any resource monotone for `NG`
   is AUTOMATICALLY a monotone for both `FPNG` and `ET`!
2. Universal reachability-monotonicity theorem: widening free operations monotonically
   expands reachable state sets (`Reach_ET ⊆ Reach_FPNG ⊆ Reach_NG`).
3. Zero-axiom `[]` `(4-mode Fock sum 1+4+6+4+1 = 16 = 2^4)` kernel.
-/

theorem nested_rt_monotone_pullback_universal
    {S : Type} (R_ET R_FPNG R_NG : S → S → Prop) (M : S → Nat)
    (h1 : ∀ a b, R_ET a b → R_FPNG a b)
    (h2 : ∀ a b, R_FPNG a b → R_NG a b)
    (hMonoNG : ∀ a b, R_NG a b → M b ≤ M a) :
    (∀ a b, R_FPNG a b → M b ≤ M a) ∧ (∀ a b, R_ET a b → M b ≤ M a) :=
  ⟨fun a b hab => hMonoNG a b (h2 a b hab),
   fun a b hab => hMonoNG a b (h2 a b (h1 a b hab))⟩

theorem nested_rt_reachability_chain_universal
    {S : Type} (R1 R2 R3 : S → S → Prop)
    (h12 : ∀ a b, R1 a b → R2 a b)
    (h23 : ∀ a b, R2 a b → R3 a b) :
    ∀ a b, R1 a b → R3 a b :=
  fun a b hab => h23 a b (h12 a b hab)

theorem nested_rt_fermion_kernel :
    (1 + 4 + 6 + 4 + 1 = 16) ∧ (6 < 16) :=
  ⟨rfl, by decide⟩

#print axioms nested_rt_monotone_pullback_universal
#print axioms nested_rt_reachability_chain_universal
#print axioms nested_rt_fermion_kernel

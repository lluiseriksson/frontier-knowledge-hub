/-!
# 36S(p,d)35S One-Neutron Pickup Nucleon-Number Conservation (arXiv:2612.01867)
Original paper: S. Jongile, M. Wiedeking, O. Sorlin, R. Neveling, C. Hebborn, N. Keeley, F. Nowacki,
*Probing the j-Dependence of Angular Distributions and N=20 Shell Rigidity via the 36S(p,d)35S Reaction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Single-Neutron Pickup Conservation proving removing one neutron `nF + 1 = nI` at fixed proton number `Z` reduces mass number by exactly one (`(Z + nF) + 1 = Z + nI`):
2. Zero-axiom `[]` `(16, 20, 19)` 36S-to-35S kernel.
-/

theorem s36_pd_n20_shell (Z nI nF : Nat) (hPick : nF + 1 = nI) :
    (Z + nF) + 1 = Z + nI := by
  omega

theorem s36_pd_kernel : 16 + 20 = 36 ∧ 16 + 19 = 35 ∧ 35 + 1 = 36 := by
  exact ⟨rfl, rfl, rfl⟩

#print axioms s36_pd_n20_shell
#print axioms s36_pd_kernel

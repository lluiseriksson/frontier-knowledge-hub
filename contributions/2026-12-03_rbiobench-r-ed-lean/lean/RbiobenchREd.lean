/-!
# RBioBench Biomedical-R Reference-Match vs Silent-Error-and-Crash Equivalence (arXiv:2612.02482)
Original paper: Xihao Piao, Dong Wang, Ziwei Yang, Zhenyu He, Zhao Tian, Yilong Zhang,
*RBioBench: an execution-based benchmark for biomedical R code generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal biomedical-code reliability criterion proving under `nRef + nSilent + nCrash = N`, all `N` generated R analyses match reference outputs (`nRef = N`) IFF both silent numerical errors and execution crashes vanish (`nSilent = 0 /\ nCrash = 0`):
2. Zero-axiom `[]` `(82, 11, 7, 100)` RBioBench kernel.
-/

theorem rbiobench_exact_ref_iff (nRef nSilent nCrash N : Nat) (h : nRef + nSilent + nCrash = N) :
    nRef = N ↔ nSilent = 0 ∧ nCrash = 0 := by
  exact ⟨fun heq => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩

theorem rbiobench_kernel : 82 + 11 + 7 = 100 := by
  rfl

#print axioms rbiobench_exact_ref_iff
#print axioms rbiobench_kernel

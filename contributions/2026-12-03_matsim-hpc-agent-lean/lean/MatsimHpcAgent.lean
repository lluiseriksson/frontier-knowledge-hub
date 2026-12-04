/-!
# MATSIM-AGENTS MLIP Pre-Screening First-Principles DFT Compute-Savings Identity (arXiv:2612.03341)
Original paper: Massimiliano Lupo Pasini, Zekun Chen, Anubhav Jain,
*MATSIM-AGENTS: A Scalable Agentic AI Framework for Atomistic Materials Investigation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal HPC DFT-filtering savings proving screening `N` candidate atomic structures via MLIP so only `k <= N` require expensive first-principles DFT (`c` core-hours each) saves exact `(N - k) * c` core-hours:
2. Zero-axiom `[]` 500-to-35 MATSIM-AGENTS HPC kernel.
-/

theorem matsim_dft_prescreen_savings (k N c : Nat) (h : k ≤ N) :
    N * c - k * c = (N - k) * c := by
  have h1 : k * c + (N - k) * c = N * c := by
    rw [← Nat.add_mul, Nat.add_sub_of_le h]
  omega

theorem matsim_kernel : 500 * 120 - 35 * 120 = (500 - 35) * 120 := by
  rfl

#print axioms matsim_dft_prescreen_savings
#print axioms matsim_kernel

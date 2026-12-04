/-!
# HPC Navigator Scheduler-Enforced Shared GPU Quota Safety Invariant (arXiv:2612.00960)
Original paper: Sebastian Haan,
*HPC Navigator: A Researcher's App for Using Shared GPU Clusters with AI Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quota-admission invariant proving scheduler-gated GPU job admission (`if used + req <= cap then used + req else used`) never exceeds cluster capacity `cap` across arbitrary job-request sequences:
2. Zero-axiom `[]` 16-GPU cluster quota kernel.
-/

def hpcAdmit (cap used req : Nat) : Nat :=
  if used + req ≤ cap then used + req else used

def hpcRun (cap used : Nat) : List Nat → Nat
  | [] => used
  | r :: rs => hpcRun cap (hpcAdmit cap used r) rs

theorem hpc_admit_safe (cap used req : Nat) (h0 : used ≤ cap) :
    hpcAdmit cap used req ≤ cap := by
  unfold hpcAdmit
  split <;> omega

theorem hpc_run_safe (cap used : Nat) (reqs : List Nat) (h0 : used ≤ cap) :
    hpcRun cap used reqs ≤ cap := by
  induction reqs generalizing used with
  | nil => exact h0
  | cons r rs ih =>
    simp only [hpcRun]
    exact ih (hpcAdmit cap used r) (hpc_admit_safe cap used r h0)

theorem hpc_kernel : hpcRun 16 10 [4, 8, 2, 5] = 16 := by
  rfl

#print axioms hpc_admit_safe
#print axioms hpc_run_safe
#print axioms hpc_kernel

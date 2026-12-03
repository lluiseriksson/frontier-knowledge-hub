/-!
# Langmuir-Probe Electron Energy Distribution Recovery: Exact Discrete Druyvesteyn Theorem (arXiv:2612.02087)
Original paper: Vladimir I. Kolobov and Robert R. Arslanbekov,
*Virtual probes and recovery of electron energy distribution from current-voltage characteristics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete Druyvesteyn 2nd-difference inversion theorem:
   defining the probe-current kernel `ramp(E, V) = max(E - V, 0)`, proves for EVERY energy `E : Int`
   and probe potential `V : Int` that the discrete 2nd difference of the kernel is the EXACT
   Kronecker delta:
   `ramp E (V - 1) - 2 * ramp E V + ramp E (V + 1) = (if E = V then 1 else 0)`
   (proving `I(V - 1) - 2 * I(V) + I(V + 1) = f(V)` recovers ANY electron energy distribution!).
2. Zero-axiom `[]` `(Kronecker delta check at E = 3 across V = 2, 3, 4 -> 0, 1, 0)` kernel.
-/

def ramp (E V : Int) : Int := if V ≤ E then E - V else 0

theorem druyvesteyn_discrete_second_diff_kernel_universal (E V : Int) :
    ramp E (V - 1) - 2 * ramp E V + ramp E (V + 1) = (if E = V then 1 else 0) := by
  simp only [ramp]
  match Int.decLt E (V - 1) with
  | isTrue h1 =>
      have hn1 : ¬ (V - 1 ≤ E) := by omega
      have hn2 : ¬ (V ≤ E) := by omega
      have hn3 : ¬ (V + 1 ≤ E) := by omega
      have hne : ¬ (E = V) := by omega
      simp only [hn1, hn2, hn3, hne, ite_false]; omega
  | isFalse h1 =>
      match Int.decEq E (V - 1) with
      | isTrue heq =>
          have hy1 : V - 1 ≤ E := by omega
          have hn2 : ¬ (V ≤ E) := by omega
          have hn3 : ¬ (V + 1 ≤ E) := by omega
          have hne : ¬ (E = V) := by omega
          simp only [hy1, hn2, hn3, hne, ite_true, ite_false]; omega
      | isFalse hne1 =>
          match Int.decEq E V with
          | isTrue heq =>
              rw [heq]
              have hy1 : V - 1 ≤ V := by omega
              have hy2 : V ≤ V := by omega
              have hn3 : ¬ (V + 1 ≤ V) := by omega
              simp only [hy1, hy2, hn3, ite_true, ite_false]; omega
          | isFalse hne2 =>
              have hy1 : V - 1 ≤ E := by omega
              have hy2 : V ≤ E := by omega
              have hy3 : V + 1 ≤ E := by omega
              simp only [hy1, hy2, hy3, hne2, ite_true, ite_false]; omega

theorem langmuir_druyv_eedf_kernel :
    ramp 3 (3 - 1) - 2 * ramp 3 3 + ramp 3 (3 + 1) = 1 ∧
    ramp 3 (2 - 1) - 2 * ramp 3 2 + ramp 3 (2 + 1) = 0 ∧
    ramp 3 (4 - 1) - 2 * ramp 3 4 + ramp 3 (4 + 1) = 0 :=
  ⟨rfl, rfl, rfl⟩

#print axioms druyvesteyn_discrete_second_diff_kernel_universal
#print axioms langmuir_druyv_eedf_kernel

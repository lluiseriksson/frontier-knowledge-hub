/-!
# On-Device Computer-Using Agent Telemetry: Prefill + Decode SLA Latency Budget (arXiv:2612.02758)
Original paper: Samreen Anjum, Muhammad Saad, Ibrahim AbuAlhaol, and Gwenael Poitau,
*Beyond Binary Benchmarks: Telemetry-Grounded Evaluation of On-Device Computer-Using Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal on-device SLM step-latency theorem (`T = Tpre + N * ttok`):
   for per-token latency `ttok > 0`, token counts `N1 < N2`, and SLA budget `Tpre + N2 * ttok <= Tsla`,
   proves strict latency growth `Tpre + N1 * ttok < Tpre + N2 * ttok` AND strict SLA compliance
   for every shorter output (`Tpre + N1 * ttok < Tsla`)!
2. Zero-axiom `[]` `(Tpre = 150 ms, ttok = 20 ms: 20 tok -> 550 ms < 950 ms at 40 tok <= 1000 ms)` kernel.
-/

theorem ondevice_cua_latency_sla_universal (Tpre ttok N1 N2 Tsla : Nat)
    (ht : 0 < ttok) (hN : N1 < N2) (hsla : Tpre + N2 * ttok ≤ Tsla) :
    Tpre + N1 * ttok < Tpre + N2 * ttok ∧ Tpre + N1 * ttok < Tsla := by
  have h1 : N1 * ttok < N2 * ttok := Nat.mul_lt_mul_of_pos_right hN ht
  exact ⟨by omega, by omega⟩

theorem ondevice_cua_sla_kernel :
    (150 + 20 * 20 = 550) ∧ (150 + 40 * 20 = 950) ∧ (550 < 950) ∧ (950 ≤ 1000) :=
  ⟨rfl, rfl, by decide, by decide⟩

#print axioms ondevice_cua_latency_sla_universal
#print axioms ondevice_cua_sla_kernel

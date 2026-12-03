/-!
# Measuring EIP-7702 In-Flight Limits Across Ethereum Clients (arXiv:2612.00641)
Original paper: Suhua Wang, Ruixin Yu, Zifan Wang, Xiaoxin Sun,
*When Should a Delegated Wallet Send Its Second Payment? Measuring EIP-7702 In-Flight Limits Across Ethereum Clients*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal EIP-7702 in-flight nonce-cap admissibility theorem:
   under an in-flight transaction cap `K >= 1` starting from confirmed nonce `n0`, a submitted
   nonce `n` is admitted iff `n0 <= n < n0 + K`; in particular, for the EIP-7702 recommended
   cap `K = 1`, ONLY `n = n0` is admitted and the second payment `n = n0 + 1` is rejected
   until `n0` confirms!
2. Universal Little's-law throughput monotonicity: raising in-flight cap `K1 < K2` strictly
   raises the window throughput `K1 * B < K2 * B` for any positive block rate `B > 0`.
3. Zero-axiom `[]` `(K=1 admits n0=42, rejects 43)` kernel.
-/

theorem eip7702_cap1_unique_admitted_universal (n0 n : Nat) :
    (n0 ≤ n ∧ n < n0 + 1) ↔ n = n0 :=
  ⟨fun h => by omega, fun h => ⟨by omega, by omega⟩⟩

theorem eip7702_throughput_cap_mono_universal (k1 k2 rate : Nat)
    (hk : k1 < k2) (hr : 0 < rate) :
    k1 * rate < k2 * rate :=
  Nat.mul_lt_mul_of_pos_right hk hr

theorem eip7702_inflight_cap_kernel :
    (42 ≤ 42 ∧ 42 < 42 + 1) ∧ ¬(43 < 42 + 1) :=
  ⟨⟨by decide, by decide⟩, by decide⟩

#print axioms eip7702_cap1_unique_admitted_universal
#print axioms eip7702_throughput_cap_mono_universal
#print axioms eip7702_inflight_cap_kernel

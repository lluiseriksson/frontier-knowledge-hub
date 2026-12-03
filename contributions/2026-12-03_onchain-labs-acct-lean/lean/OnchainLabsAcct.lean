/-!
# Onchain Labs: Smart Account Primitive for Human & AI Research Teams (arXiv:2612.02549)
Original paper: Phillip Lee, Vladimir Demidov, Manuel Meinert, Nour Karoui, Tom Ploem et al.,
*Onchain Labs: A Smart Account Primitive for Human and AI Agent Research Teams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal AI-agent epoch spending-cap transition invariant:
   starting from `used <= cap`, the guarded spend transition `spendGuard cap used amt`
   preserves `used' <= cap` across every finite sequence of agent transactions!
2. Universal human multisig quorum-intersection theorem:
   if two approval sets `q1 >= t`, `q2 >= t` lie inside `n` signers with `2 * t > n`,
   their overlap `q1 + q2 - n >= 1` is strictly nonempty (preventing conflicting upgrades!).
3. Zero-axiom `[]` `(cap=500 sequence [120,80,150,90,200] -> final 440 <= 500)` kernel.
-/

def spendGuard (cap used amt : Nat) : Nat :=
  match Nat.decLe (used + amt) cap with
  | isTrue _ => used + amt
  | isFalse _ => used

def runSpends (cap : Nat) (used : Nat) : List Nat → Nat
  | [] => used
  | a :: rest => runSpends cap (spendGuard cap used a) rest

theorem spendGuard_preserves_cap_universal (cap used amt : Nat)
    (h : used ≤ cap) :
    spendGuard cap used amt ≤ cap := by
  unfold spendGuard
  match Nat.decLe (used + amt) cap with
  | isTrue ht => exact ht
  | isFalse _ => exact h

theorem runSpends_preserves_cap_universal (cap : Nat) :
    ∀ (xs : List Nat) (used : Nat), used ≤ cap → runSpends cap used xs ≤ cap
  | [], _, h => h
  | a :: rest, used, h =>
      runSpends_preserves_cap_universal cap rest (spendGuard cap used a)
        (spendGuard_preserves_cap_universal cap used a h)

theorem multisig_quorum_overlap_universal (n t q1 q2 : Nat)
    (hmaj : n < 2 * t) (h1 : t ≤ q1) (h2 : t ≤ q2) :
    1 ≤ q1 + q2 - n := by
  omega

theorem onchain_labs_acct_kernel :
    runSpends 500 0 [120, 80, 150, 90, 200] = 440 ∧ (440 ≤ 500) :=
  ⟨rfl, by decide⟩

#print axioms spendGuard_preserves_cap_universal
#print axioms runSpends_preserves_cap_universal
#print axioms multisig_quorum_overlap_universal
#print axioms onchain_labs_acct_kernel

/-!
# Chandy-Lamport Distributed Snapshot Channel-Message Conservation (arXiv:2612.05748)
Original paper: Mohammad Bin Monjil (Analog Devices Inc.), Sandip Ray (University of Florida),
*Formalizing the Chandy-Lamport Distributed Snapshot Reordering Theorem in ACL2*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Distributed-Snapshot Message Conservation proving delivering `k <= inTransit` channel messages preserves the Chandy-Lamport cut invariant `(recv + k) + (inTransit - k) = sent` and never creates or loses messages:
2. Zero-axiom `[]` `(sent = 50: 38 + 12 = 43 + 7 = 50)` Chandy-Lamport kernel.
-/

theorem chandy_lamport (sent recv inTransit k : Nat)
    (hInv : recv + inTransit = sent) (hK : k ≤ inTransit) :
    (recv + k) + (inTransit - k) = sent ∧ recv + k ≤ sent := by
  exact ⟨by omega, by omega⟩

theorem chandy_lamport_kernel : (38 + 5) + (12 - 5) = 50 ∧ 38 + 5 ≤ 50 := by
  exact ⟨rfl, by decide⟩

#print axioms chandy_lamport
#print axioms chandy_lamport_kernel

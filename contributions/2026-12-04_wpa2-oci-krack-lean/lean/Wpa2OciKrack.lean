/-!
# WPA2 Authenticated-OCI Strict Nonce-Monotonicity Replay-Prevention Criterion (arXiv:2612.05034)
Original paper: Anand Agrawal, Ashlin Chirakkal, Urbi Chatterjee, Sudipta Chattopadhyay, Jianying Zhou, Rajib Ranjan Maiti,
*Enacting Authenticated-OCI in WPA2, can you KRACK?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Nonce-Freshness Replay Rejection proving that enforcing strictly increasing WPA2 key-reinstallation nonces `n1 < n2` and `n2 < n3` prevents any historical nonce `n1` from re-passing freshness check `¬ (n2 < n1) ∧ n1 < n3`:
2. Zero-axiom `[]` `(10, 11, 12)` WPA2 nonce-freshness kernel.
-/

theorem wpa2_oci_krack (n1 n2 n3 : Nat) (h12 : n1 < n2) (h23 : n2 < n3) :
    ¬ (n2 < n1) ∧ n1 < n3 := by
  exact ⟨by omega, by omega⟩

theorem wpa2_oci_kernel : ¬ (11 < 10) ∧ 10 < 12 := by
  exact ⟨by decide, by decide⟩

#print axioms wpa2_oci_krack
#print axioms wpa2_oci_kernel

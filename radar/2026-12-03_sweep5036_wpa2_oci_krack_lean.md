# Sweep #5036 — Enacting Authenticated-OCI in WPA2, can you KRACK?: Constructive Lean 4 Universal Nonce-Freshness Replay Rejection proving that enforcing strictly increasing WPA2 key-reinstallation nonces `n1 < n2` and `n2 < n3` prevents any historical nonce `n1` from re-passing freshness check `¬ (n2 < n1) ∧ n1 < n3` (`arXiv:2612.05034`)

- **Date (UTC):** 2026-12-04T19:00:01Z
- **Original author(s):** Anand Agrawal, Ashlin Chirakkal, Urbi Chatterjee, Sudipta Chattopadhyay, Jianying Zhou, Rajib Ranjan Maiti ([arXiv:2612.05034](https://arxiv.org/abs/2612.05034))
- **Contribution:** `contributions/2026-12-04_wpa2-oci-krack-lean` (#4890)
- **Verification:** Python `0/0/0` (`2d61f4436770d9b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Nonce-Freshness Replay Rejection proving that enforcing strictly increasing WPA2 key-reinstallation nonces `n1 < n2` and `n2 < n3` prevents any historical nonce `n1` from re-passing freshness check `¬ (n2 < n1) ∧ n1 < n3` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (WPA2 Authenticated-OCI Strict Nonce-Monotonicity Replay-Prevention Criterion) (`0/0/0`):** exact arithmetic audit (`2d61f4436770d9b2`).

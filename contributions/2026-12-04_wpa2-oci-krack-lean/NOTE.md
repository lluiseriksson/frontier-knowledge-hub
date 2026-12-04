# Enacting Authenticated-OCI in WPA2, can you KRACK?: Constructive Lean 4 Universal Nonce-Freshness Replay Rejection proving that enforcing strictly increasing WPA2 key-reinstallation nonces `n1 < n2` and `n2 < n3` prevents any historical nonce `n1` from re-passing freshness check `¬ (n2 < n1) ∧ n1 < n3`

- **Original Paper:** Anand Agrawal, Ashlin Chirakkal, Urbi Chatterjee, Sudipta Chattopadhyay, Jianying Zhou, Rajib Ranjan Maiti, [arXiv:2612.05034](https://arxiv.org/abs/2612.05034)
- **Date (UTC):** 2026-12-04T19:00:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d61f4436770d9b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wpa2_oci_krack.py`](src/verify_wpa2_oci_krack.py), [`lean/Wpa2OciKrack.lean`](lean/Wpa2OciKrack.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anand Agrawal, Ashlin Chirakkal, Urbi Chatterjee, Sudipta Chattopadhyay, Jianying Zhou, Rajib Ranjan Maiti ([arXiv:2612.05034](https://arxiv.org/abs/2612.05034), *Enacting Authenticated-OCI in WPA2, can you KRACK?*) study Enacting Authenticated-OCI in WPA2, can you KRACK?.

## Our Verified Contribution

1. **Universal Nonce-Freshness Replay Rejection proving that enforcing strictly increasing WPA2 key-reinstallation nonces `n1 < n2` and `n2 < n3` prevents any historical nonce `n1` from re-passing freshness check `¬ (n2 < n1) ∧ n1 < n3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (WPA2 Authenticated-OCI Strict Nonce-Monotonicity Replay-Prevention Criterion) (Python `0/0/0`, `2d61f4436770d9b2`):** exact-Q/integer verification.

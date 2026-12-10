# Identity Leakage in EEG-BCI Command Streams and Causal On-Device Equalization (`arXiv:2612.08884`)

- **Cycle:** `#3166` | **Contrib:** `#25421` | **Sweep:** `#28292`
- **Opportunity ID:** `OPP-2026-12-10-28197`
- **Domain:** `Cryptography and Security / HCI / Signal Processing (cs.CR; cs.HC; eess.SP)`
- **Python Verifier (`-W error`):** [`verify_eeg_bci_identity_leakage.py`](./verify_eeg_bci_identity_leakage.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fcbcdfb6bf475e7945ad986fbf280274e14e12db926097644cea310076455bae`
- **Lean 4.36.0 Module:** [`EegBciIdentityLeakage.lean`](./EegBciIdentityLeakage.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Markov Bayes processing inequality S -> M -> Z -> R prop:alphabet, eps-LDP posterior bound prop:ldp/eq:ldp, and selective-release thinning mass conservation eq:kl-decomp/eq:thinning.

- Verified 3 exact-Q BCI privacy suites confirming Bayes guessing monotonicity P_g(S|R) <= P_g(S|Z) <= P_g(S|M), LDP upper ratios, and causal thinning mass 1
- Formalized 20 Init-only Lean 4.36.0 theorems including data_processing_bayes_chain, ldp_posterior_le_one, and selective_release_acted_scale (ALL_ZERO_BAD)

# Sweep #28292 — Identity Leakage in EEG-BCI Command Streams and Causal On-Device Equalization (`arXiv:2612.08884`, Cycle #3166)

- **Date:** 2026-12-10
- **Paper:** *Identity Leakage in EEG-BCI Command Streams and Causal On-Device Equalization*, `arXiv:2612.08884` (`Cryptography and Security / HCI / Signal Processing (cs.CR; cs.HC; eess.SP)`)
- **Contribution:** [#25421 — `contributions/2026-12-10_eeg_bci_identity_leakage/NOTE.md`](../contributions/2026-12-10_eeg_bci_identity_leakage/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28197` | **Verifier SHA-256:** `fcbcdfb6bf475e7945ad986fbf280274e14e12db926097644cea310076455bae`
- **Verification:** **CLEAN PASS** — `python -W error verify_eeg_bci_identity_leakage.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EegBciIdentityLeakage.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q BCI privacy suites confirming Bayes guessing monotonicity P_g(S|R) <= P_g(S|Z) <= P_g(S|M), LDP upper ratios, and causal thinning mass 1
- Formalized 20 Init-only Lean 4.36.0 theorems including data_processing_bayes_chain, ldp_posterior_le_one, and selective_release_acted_scale (ALL_ZERO_BAD)

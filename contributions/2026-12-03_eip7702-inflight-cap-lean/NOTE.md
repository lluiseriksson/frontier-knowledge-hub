# When Should a Delegated Wallet Send Its Second Payment? Measuring EIP-7702 In-Flight Limits Across Ethereum Clients: Constructive Lean 4 Universal K=1 Unique Admitted Nonce Theorem & Little's-Law Window Throughput Monotonicity

- **Original Paper:** Suhua Wang, Ruixin Yu, Zifan Wang, Xiaoxin Sun, [arXiv:2612.00641](https://arxiv.org/abs/2612.00641)
- **Date (UTC):** 2026-12-03T17:03:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7f4a7ed8aa344ac`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_eip7702_inflight_cap.py`](src/verify_eip7702_inflight_cap.py), [`lean/Eip7702InflightCap.lean`](lean/Eip7702InflightCap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Suhua Wang, Ruixin Yu, Zifan Wang, Xiaoxin Sun ([arXiv:2612.00641](https://arxiv.org/abs/2612.00641), *When Should a Delegated Wallet Send Its Second Payment? Measuring EIP-7702 In-Flight Limits Across Ethereum Clients*) measure EIP-7702 delegated-account pending transaction caps and second-payment delays across production Ethereum clients.

## Our Verified Contribution

1. **Universal K=1 Unique Admitted Nonce Theorem & Little's-Law Window Throughput Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q EIP-7702 Nonce Window & Throughput Ceiling Audit (Python `0/0/0`, `b7f4a7ed8aa344ac`):** exact-Q/integer verification.

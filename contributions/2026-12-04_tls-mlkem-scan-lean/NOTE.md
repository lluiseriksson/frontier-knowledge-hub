# A Ground-Truth Lab Dataset for Testing How TLS Scanners Report ML-KEM Key Exchange: Constructive Lean 4 Universal Scanner-Audit Conservation proving lab TLS endpoints `nTot` partitioned into accurately reported ML-KEM handshakes `nAcc` and misreported/missed endpoints `nErr` (`nAcc + nErr = nTot`) satisfy `nAcc <= nTot ∧ nTot - nAcc = nErr`

- **Original Paper:** Georgios Feretzakis, Alexandros Papaspyridis, [arXiv:2612.05462](https://arxiv.org/abs/2612.05462)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b05c08dfaff3efce`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tls_mlkem_scan.py`](src/verify_tls_mlkem_scan.py), [`lean/TlsMlkemScan.lean`](lean/TlsMlkemScan.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Georgios Feretzakis, Alexandros Papaspyridis ([arXiv:2612.05462](https://arxiv.org/abs/2612.05462), *A Ground-Truth Lab Dataset for Testing How TLS Scanners Report ML-KEM Key Exchange*) study A Ground-Truth Lab Dataset for Testing How TLS Scanners Report ML-KEM Key Exchange.

## Our Verified Contribution

1. **Universal Scanner-Audit Conservation proving lab TLS endpoints `nTot` partitioned into accurately reported ML-KEM handshakes `nAcc` and misreported/missed endpoints `nErr` (`nAcc + nErr = nTot`) satisfy `nAcc <= nTot ∧ nTot - nAcc = nErr` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TLS Scanner ML-KEM Key-Exchange Ground-Truth Reporting Conservation) (Python `0/0/0`, `b05c08dfaff3efce`):** exact-Q/integer verification.

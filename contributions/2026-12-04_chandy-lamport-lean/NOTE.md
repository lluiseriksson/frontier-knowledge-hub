# Formalizing the Chandy-Lamport Distributed Snapshot Reordering Theorem in ACL2: Constructive Lean 4 Universal Distributed-Snapshot Message Conservation proving delivering `k <= inTransit` channel messages preserves the Chandy-Lamport cut invariant `(recv + k) + (inTransit - k) = sent` and never creates or loses messages

- **Original Paper:** Mohammad Bin Monjil (Analog Devices Inc.), Sandip Ray (University of Florida), [arXiv:2612.05748](https://arxiv.org/abs/2612.05748)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a734663a19de4c29`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chandy_lamport.py`](src/verify_chandy_lamport.py), [`lean/ChandyLamport.lean`](lean/ChandyLamport.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohammad Bin Monjil (Analog Devices Inc.), Sandip Ray (University of Florida) ([arXiv:2612.05748](https://arxiv.org/abs/2612.05748), *Formalizing the Chandy-Lamport Distributed Snapshot Reordering Theorem in ACL2*) study Formalizing the Chandy-Lamport Distributed Snapshot Reordering Theorem in ACL2.

## Our Verified Contribution

1. **Universal Distributed-Snapshot Message Conservation proving delivering `k <= inTransit` channel messages preserves the Chandy-Lamport cut invariant `(recv + k) + (inTransit - k) = sent` and never creates or loses messages (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Chandy-Lamport Distributed Snapshot Channel-Message Conservation) (Python `0/0/0`, `a734663a19de4c29`):** exact-Q/integer verification.

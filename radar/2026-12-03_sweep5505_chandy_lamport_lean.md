# Sweep #5505 — Formalizing the Chandy-Lamport Distributed Snapshot Reordering Theorem in ACL2: Constructive Lean 4 Universal Distributed-Snapshot Message Conservation proving delivering `k <= inTransit` channel messages preserves the Chandy-Lamport cut invariant `(recv + k) + (inTransit - k) = sent` and never creates or loses messages (`arXiv:2612.05748`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Mohammad Bin Monjil (Analog Devices Inc.), Sandip Ray (University of Florida) ([arXiv:2612.05748](https://arxiv.org/abs/2612.05748))
- **Contribution:** `contributions/2026-12-04_chandy-lamport-lean` (#5341)
- **Verification:** Python `0/0/0` (`a734663a19de4c29`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Distributed-Snapshot Message Conservation proving delivering `k <= inTransit` channel messages preserves the Chandy-Lamport cut invariant `(recv + k) + (inTransit - k) = sent` and never creates or loses messages (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Chandy-Lamport Distributed Snapshot Channel-Message Conservation) (`0/0/0`):** exact arithmetic audit (`a734663a19de4c29`).

# Sweep #308 — Optimal Lengths of Permutation-Invariant Quantum Codes: Higher-Order r-Particle Iterated-Laplacian Bound Giving Unbounded Omega((K/log K)d^2) Gain (Up to 5.90x at K=32) (`arXiv:2612.00683`)

- **Date (UTC):** 2026-12-02T11:51:00Z
- **Original author(s):** Yu-Xuan Zhang & Jing-Ling Chen ([arXiv:2612.00683](https://arxiv.org/abs/2612.00683))
- **Contribution:** `contributions/2026-12-02_permutation-invariant-quantum-codes-r-particle-iterated-laplacian-length-bound` (#288)
- **Verification:** Python `0/0/0` (`ded89cfbd914db99`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Pointwise $r$-Particle Coherent-State Bound & Exact Strict Family:** proves $\mathrm{Tr}(Q(z)\Delta^r Q(z)) = 4^r (n)_r^2 \|(\mathbb{I}_r \otimes \langle z^{n-r}|) P |z^n\rangle\|^2 \ge 4^r (n)_r^2 p(z)^2$ for all $1 \le r \le n$, yielding $K(n)_r^2 - (n)_r(n+q-1)_r < (K-1)(n-d)_r(n+d+q-1)_r$ for every $1 \le r \le n-d$ (recovering Zhang–Chen Eq. (119) identically at $r=1$).
  - **Unbounded $\Omega((K/\log K)d^2)$ Scaling vs Zhang–Chen's $O(d^2)$ Saturation:** strictly beats Zhang–Chen for every $K \ge 3$ on qubits (`K=3,d=3: 9->10`; `K=4,d=2: 5->6`, `d=3: 10->13`; `K=8,d=3: 11->24` `2.18x`; `K=16,d=5: 29->96` `3.31x`; `K=32,d=5: 30->177` **`5.90x`**) and qudits (`q=3,K=16,d=5: 17->26`; `q=5,K=16,d=11: 39->44`), certified axiom-free in Lean 4.

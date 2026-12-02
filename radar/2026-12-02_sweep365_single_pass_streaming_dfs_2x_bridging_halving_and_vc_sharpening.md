# Sweep #365 — Single-Pass Streaming DFS: Exact 2x Bridging-Edge Halving (2kB + 4k^2 m <= n^2), Unconditional Ladder-Corner Optimality (>= 2) & Sharp 2*tau(G)+1 Vertex-Cover Bound (`arXiv:2612.02143`)

- **Date (UTC):** 2026-12-02T17:16:26Z
- **Original author(s):** Tsun-Ming Cheung, Meng-Tsung Tsai & Tzu-Chiao Yen ([source](https://arxiv.org/abs/2612.02143))
- **Contribution:** `contributions/2026-12-02_single-pass-streaming-dfs-2x-bridging-halving-ladder-optimality-and-vc-sharpening` (#347)
- **Verification:** Python `0/0/0` (`d0da6d261aee587a`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact 2x Bridging-Edge Halving (`2*k*B + 4*k^2*m <= n^2`):** proves universally via the exact quadratic identity `(n - 2km)^2 + 4k^2 m + 2kB = n^2` that the maximum number of bridging edges satisfies `B <= (n^2 - 4k^2 m)/(2k)`, cutting the paper's `n^2/k` ceiling by an exact factor of `2x`.
  - **Unconditional `>= 2` Optimality of `lem:ladder_corner`:** proves constructively in Lean 4 that the constant `2` in Lemma `lem:ladder_corner` is strictly unimprovable via an explicit witness family.
  - **Sharp Vertex-Cover DFS Tree Bound `2*tau(G) + 1 <= 3*tau(G)` + Connected `K_{1,3}` Witness:** sharpens the vertex-cover-parameterized DFS bound from `3*tau(G)` down to `2*tau(G) + 1` and certifies sharpness on the connected star `K_{1,3}` (`tau = 1`, bound `3`).

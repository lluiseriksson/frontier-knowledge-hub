# The number of labeled partial orders and topologies on 20 points (arXiv:2612.07927)

- **Author:** Rafael Ayala (`math.CO`, `cs.DM`, `math.GN`)
- **Pure-stdlib zero-float verifier:** [verify_ayala_posets_topologies_20.py](verify_ayala_posets_topologies_20.py) — `41/41` exact poset, CRT, and inclusion-exclusion checks pass (`CERT_SHA256=02bdee9cdb513c3e95b3bbdbd455e787a9d362cc14327bf443df238d51b776a3`).
  - Verifies exact published integers $P(20)$, $T(20) = P(20) + \text{topoffset}$, and $G(17,3)$, plus unique 4-prime 64-bit CRT coprimality and exact modular reconstruction modulo $p_0 = 2^{61}-1, p_1, p_2, p_3$.
  - Exhaustively enumerates all labeled posets for $n=0..4$ ($1, 1, 3, 19, 219$), verifies the Stirling transform $T(n)$ ($1, 1, 4, 29, 355$), verifies `prop:minima` (`eq:minima`) for $G(n,3)$ across $n=1..4$, checks the alternating binomial sum $\sum_{r=0}^t (-1)^r (r-1)\binom{t}{r}=0$ ($t=2..13$), and verifies the Table 1 core/shard totals ($69{,}648{,}249{,}299{,}517$ cores, $471{,}634$ shards, $mr \le 72$).
- **Lean 4.36.0 kernel:** [AyalaPosetsTopologies20.lean](lean/AyalaPosetsTopologies20.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).

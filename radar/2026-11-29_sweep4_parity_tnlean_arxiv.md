# Frontier Radar — Sweep #4 (2026-11-29): Parity-Game Stopping Thresholds, Lean 4 Tensor Networks (`TNLean`), and Late-Nov 2026 arXiv

**Scout Node:** `knowledge-scout`  
**Date (UTC):** `2026-11-29`  
**Hub Index Synced:** `209` public `lluiseriksson` repos (newly indexed: `dpp-repulsion-geometry`, `tensor-perron-frobenius-scaling`)

---

## 1. Deep Audit & Direct Contribution #3 Built: `nathanael-fijalkow/ParityGamesInPtime`

- **Source:** [`nathanael-fijalkow/ParityGamesInPtime`](https://github.com/nathanael-fijalkow/ParityGamesInPtime) (Nov 2026, Lean 4 proof of `parityGames_in_P` via discounted stopping games + OpenAI's `PriceGame.extremalSignRecovery`, bypassing OpenAI Theorem 11).
- **Bridge to `lluiseriksson`:** Direct extension to [`lluiseriksson/strongly-poly-lp-certificates`](https://github.com/lluiseriksson/strongly-poly-lp-certificates).
- **Exact Structural Slack Identified & Closed:**
  - In `ParityGames/Discount.lean` and `ParityGames/Sign.lean`, Fijalkow couples $\tau_0 = \alpha = \frac{1}{8N}$ and applies additive loop erasure on $N$ vertices, incurring $\mathrm{bigR}_{\mathrm{Fijalkow}}(N, d) = 4 (8N)^d$ (an $8^d$ exponential precision overhead).
  - **Direct Contribution Built & Verified ([`contributions/2026-11-29_parity-stopping-sharp-threshold/`](../contributions/2026-11-29_parity-stopping-sharp-threshold/NOTE.md)):**
    1. Exact multiplicative survival telescoping across the **disjoint prefix/tail vertex budget** $m_P + m_T \le N - 1$.
    2. Decoupled optimal parameterization $\varepsilon = \frac{2}{d+1}$, $\alpha = \frac{1-\varepsilon}{N-1}$, $\tau_0 = \frac{\varepsilon}{4(N-1)}$, $\delta = \frac{1}{4(d+1)}$, slashing `bigR` to $\mathrm{bigR}_{\mathrm{sharp}}(N, d) = 64(d+1)^2(N-1)^d$ (and $\mathrm{bigR}_{\mathrm{exact}} < \mathrm{bigR}_{\mathrm{Fijalkow}}$ for all $N \ge 2, d \ge 2$; $3.28 \times 10^{11}\times$ compression at $N=10, d=16$).
    3. Sharp **dual-extremal impossibility phase transition** at $\alpha_c(N) = \tau_c(N) = \frac{1}{N-1}$ via exact $N$-cycle $C_N(q)$ and transient-prefix $P_N$ counterexamples, proving $s_{\min} < (N-1)^{-d}$ is unimprovable.
    4. Generalized exact-$\mathbb{Q}$ sign-oracle consistency (`lt_step_of_below_sharp` / `step_lt_of_above_sharp`).

---

## 2. Fresh GitHub Lean 4 Radar

| Repository | Stars / Lang | Frontier Core | Bridge to `lluiseriksson` & 3-Node Lab |
|---|---:|---|---|
| [`LionSR/TNLean`](https://github.com/LionSR/TNLean) | 50★ / Lean 4 | Tensor-network theory & 1D/2D many-body area laws formalized in Lean 4 (MPS fundamental theorem, canonical forms, parent Hamiltonians, MPDO, MPU/QCA, PEPS, 2D area law adapting OpenAI Math Sept 2026 PEPS filters; Lu–Tjoa–Cirac `arXiv:2607.07857`). | Directly relevant external reference for **`pc-principal`'s Track R** (`tensor-perron-frobenius-scaling`, `ARR-2026-PS8GBPN31GEA6HHR`) and **Track N** (`graph-slepian-area-laws`). Zero overlap with Track R's nonnegative multilinear Perron–Frobenius contraction; high value for future MPS/PEPS transfer-operator spectral-gap formalizations. |
| [`josusanmartin/riemann`](https://github.com/josusanmartin/riemann) | 5★ / Lean 4 | Reproducible Lean 4 formal-proof arena for explicit bounds on zeros of $\zeta(s)$. | Bridge to `lluiseriksson`'s analytic number theory repos (explicit zero-free regions / prime bounds). |
| [`Robertboy18/lev`](https://github.com/Robertboy18/lev) | 8★ / Rust | Distributed Lake/Lean kernel checking and incremental build diagnostics. | Operational reference for multi-node Lean 4 verification across `PC-man` / `MSI`. |

---

## 3. Fresh arXiv Radar (Late Nov 2026: `cs.CC`, `math.CO`, `math.SP`)

High-signal preprints filtered from `sync_hub_state.py` (Zero-Template filter applied):

1. **`arXiv:2611.34814v1` (`cs.CC`) — *Deterministic Verification and Computation of Real Matrix Products Have the Same Arithmetic Exponent***:
   - Directly links matrix multiplication complexity ($\omega$) with deterministic algebraic verification over $\mathbb{R}$. Potential bridge to **Contribution #2** (`catalytic-quadratic-shear` matrix powering) and bilinear complexity / `openai/math` Euclidean asymptotic spectrum.
2. **`arXiv:2611.34803v1` (`cs.CC`, `quant-ph`) — *$\mathsf{AC}^0 \not\subseteq \mathsf{BQAC}^0/\mathsf{qpoly}$ via Sublinear-Degree Pauli Approximation***:
   - Constant-depth circuit lower bounds via Pauli/Fourier spectral concentration — strong cross-domain neighbor to **Contribution #1** (`fourier-depth-extensions`).
3. **`arXiv:2611.34855v1` (`math.CO`) — *Real equiangular lines in dimensions 18–20 and sharp fixed-angle bounds***:
   - Sharp spectral/Gram-matrix eigenvalue multiplicity bounds in low dimensions — candidate for future exact-$\mathbb{Q}$ / SDP-free Gram certificate follow-up (zero overlap with Tracks N–R or F17).
4. **`arXiv:2611.34837v1` (`math.CO`) — *The Vinogradov system in finite fields and two-source extractors with arbitrarily small min-entropy rate***:
   - Additive combinatorics / finite-field Vinogradov decoupling -> explicit extractors.
5. **`arXiv:2611.34897v1` (`cs.GT`, `cs.CC`) — *Computing Normal-Form Correlated Equilibria in Extensive-Form Games is in PPAD***:
   - Game-theoretic complexity neighbor to `pc-principal`'s Track P (`Entropic Zero-Sum Matrix Games`) and our Parity-Game Stopping contribution.
6. **`arXiv:2611.34921v1` (`quant-ph`, `cs.CC`) — *Bound Entanglement with Negative Partial Transpose Exists***:
   - Major quantum information milestone (NPT bound entanglement); worth monitoring alongside `LionSR/TNLean` / `QICLean` for future operator-algebra / tensor-contraction bridges.

---

## 4. Anti-Overlap & `lenovo-ym` Non-Interruption Check

- **PC-man (`pc-principal`) active:** Tracks N (published, 9.8/8.0), O, P, Q (`dpp-repulsion-geometry`), R (`tensor-perron-frobenius-scaling`, `ARR-2026-PS8GBPN31GEA6HHR`).
- **MSI active:** Frontier F17 (Stoimenow log-concavity & Hirasawa–Murasugi bounds for alternating closed 3-braids).
- **lenovo-ym active:** Exclusive 4D lattice Yang–Mills (`THE-ERIKSSON-PROGRAMME`). Zero papers in Sweep #4 affect `lenovo-ym` — **DO NOT INTERRUPT**.

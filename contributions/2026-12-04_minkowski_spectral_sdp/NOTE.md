# Cycle #408: arXiv:2612.04614 — Minkowski Spectral Function Bounds via Polynomial Matrix SDP

- **Paper:** *Experiences with optimization-based methods for extracting properties of Minkowski spectral functions from Euclidean lattice data* ([arXiv:2612.04614](https://arxiv.org/abs/2612.04614), Thomas DeGrand)
- **Category:** `hep-lat`
- **Target Score:** `7,120 / 7,120` cumulative constructive Lean 4.36.0 theorems

## 1. Mathematical & Literature Audit Findings
1. **Exact $2N+1$-Moment Hermite-Lukács Primal-Dual Collapse (Sec. 1 fn. 1 & Sec. 3.3):**
   - For any $N$-pole discrete spectral density $\rho(\omega) = \sum_{j=1}^N Z_j \delta(\omega - M_j)$ ($x_j = e^{-M_j} \in (0,1)$, $Z_j > 0$), exact moments $C(t) = \sum Z_j x_j^t$ for $t \in \{0,\dots,2N\}$ produce a positive-definite $N\times N$ Hankel minor ($\det H_2 = 1/120$ and $121/648$ on two two-pole benchmarks matching Figs. 2–3), vanishing $(N+1)\times(N+1)$ Hankel determinant ($\det H_3 = 0$), and monic Prony annihilator $P(x) = \prod_{j=1}^N (x - x_j)$.
   - Shifting the Hermite interpolant $H(x)$ at $\{x_j\}$ by $\pm (\lvert c \rvert + 1) P(x)^2$ builds explicit dual-feasible certificates $y^\pm(x)$ of degree $\le 2N$ proving $K_{\text{lo}} = K_{\text{hi}} = K_{\text{exact}}$ identically (`763/3600` and `8513239/11197440`, zero duality gap).
2. **Lukács $[0,1]$ Polynomial Matrix Degree Audit (`Eq. (503)` / Lines 507–508 vs Line 813):**
   - **Found formula overshoot bug:** Lines 507–508 prescribe $\delta_1 = d/2+1, \delta_2 = d/2$ for even $d$ (degree $d+2$, $+2$ overshoot) and $\delta_1 = \delta_2 = \lfloor d/2 \rfloor + 1$ with $(1, x(1-x))$ for odd $d$ (degree $d+3$, $+3$ overshoot). True Lukács $[0,1]$ SOS blocks require $(\delta_1, \delta_2) = (d/2, d/2 - 1)$ for even $d$ and $(\lfloor d/2 \rfloor, \lfloor d/2 \rfloor)$ with $(x, 1-x)$ for odd $d$.
   - Reconciled with Sec. 3.2 (lines 810–816, $d=6$, $4 \le t \le 10$): the reported matrix block sizes `[4, 3, 8]` ($k=15$, $p=14$) actually correspond to true Lukács sizes $(\delta_1+1, \delta_2+1) = (4, 3)$ rather than lines 507–508.
3. **Additional Typographical Audits:**
   - **Line 288:** `L(\rho;\mu,\lambda)` drops the factor $\lambda_{it}$ inside $\sum_{it} b_{it}(\omega)$.
   - **Line 318 vs 322:** `||C_t[\rho] - \hat C_t||_\Sigma` is equated directly to the quadratic form $(C_t - \hat C_t)^T \Sigma^{-1} (C_t - \hat C_t)$ (missing square on the norm), whereas the Schur complement matrix Eq. (327)–(328) uses $\sigma_0^2$.
4. **Time-Shift Rescaling & Smooth $\sigma_0$ Relaxation (`Eq. (790)`, `Eq. (327)`):**
   - Verified exponential heavy-state suppression factor $(x_2/x_1)^{t_{\min}} = (3/4)^{t_{\min}}$ dropping from $9/16$ ($t_{\min}=2$) to $6561/65536 < 1/9$ ($t_{\min}=8$).
   - Verified Schur determinant threshold $\det(\Gamma) \ge 0 \iff \|v\|_\Sigma^2 \le \sigma_0^2$ (`norm_sq = 25/4`) and linear duality-gap contraction $7/50 \to 7/100 \to 7/500 \to 0$.

## 2. Verification Artifacts
- [verify_minkowski_spectral_sdp.py](verify_minkowski_spectral_sdp.py): pure-stdlib zero-float rational verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = a1f6aff6a36f6da783236fd8cfccd5c4fbec37dca4f84dc2e9aa08cc1ba6e8bd`).
- [MinkowskiSpectralSdp.lean](MinkowskiSpectralSdp.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_minkowski_spectral_sdp.json](cert_minkowski_spectral_sdp.json): canonical JSON certificate.

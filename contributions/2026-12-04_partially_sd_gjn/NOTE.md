# Cycle #396 — arXiv:2612.05658: Partially State-Dependent Generalized Jackson Network and Its Heavy Traffic Limit

- **Author:** Masakiyo Miyazawa (Tokyo University of Science)
- **Target:** `arXiv:2612.05658` (`math.PR`) — *Partially state-dependent generalized Jackson network and its heavy traffic limit: Nonstandard semimartingale approaches*
- **Contribution Directory:** `contributions/2026-12-04_partially_sd_gjn/`
- **Verifier:** `verify_partially_sd_gjn.py` (pure Python stdlib + `fractions.Fraction`, **zero floats**, exact `Fraction` `(I - P)^{-1}` Neumann invertibility & M-matrix reflection, Skorohod path simulation & complementarity, Daley–Miyazawa telescoping event balance `N = U + M + R - T_0`, `App. limit-bni` exact asymptotic decomposition identity, and exact `App. G-PD` variance quadratic form + Sylvester minor positive definiteness!)
- **Formalization:** `PartiallySdGjn.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Exact Open-Network Routing Invertibility & Traffic Equations (`Sec. 4`, `heavy-h4`, `Lem. limit-hbni`):**
   - Verified $(I - P)^{-1} = \sum_{m \ge 0} P^m$ exact `Fraction` convergence/invertibility, reflection $R = I - P^T$, and exact solution of the heavy-traffic balance $(I - P^T)\widehat\mu(u) = \widehat\lambda(u)$ across 2-, 3-, and 4-station Jackson networks (tandem, feedback cycle, diamond split-merge).
   - Verified the dummy-service-speed decomposition $b_i(u) = \widetilde b_i(u) + \sum_k \widetilde\mu_k(u) \mathbf{1}(u_k = 0)(\delta_{ki} - p_{ki})$ (`Eq. bni-2`) and the exact algebraic decomposition of $n^{1/2}\widehat{\widetilde b}^{(n)}_i(u) - b_i(u)$ (`App. limit-bni`).
2. **Discrete-Event Daley–Miyazawa Decomposition & Skorohod Reflection (`Lem. Mnedi-mar`, `Lem. Lni-SM1`, `Lem. Skorohod`):**
   - Simulated exact rational interarrival/service event schedules $(T_{A,i}(k), T_{S,i}(k))$ verifying $N^{(n)}_{e,i}(t) = \int_0^t \lambda^{(n)}_i(L^{(n)}(s))\,ds + M^{(n)}_{e,i}(t) + R^{(n)}_{e,i}(t) - T_{A,i}(0)$ identically at every event epoch, along with Skorohod nonnegativity $L^{(n)}(t) = H^{(n)}(t) + (I - (P^{(n)})^T) I^{(n)}(t) \ge 0$ and complementarity $\int_0^t L^{(n)}_i(s)\,dI^{(n)}_i(s) = 0$.
3. **Diffusion Covariance Matrix `\Gamma(u)` & `\Gamma^{(d)}(u)` Positive Definiteness Audit (`Eqs. ga-ij, beta`, `App. G-PD`):**
   - Audited `App. G-PD` line 2296: proved the complete open-network quadratic identity
     $$\sum_{i,j=1}^K \beta_{k,i,j} x_i x_j = p_{k0} \sum_{i=1}^K p_{ki} x_i^2 + \frac{1}{2}\sum_{i,j=1}^K p_{ki} p_{kj} (x_i - x_j)^2 + \sigma_{S,k}^2 \Big(\sum_{i=1}^K (p_{ki} - \delta_{k,i}) x_i\Big)^2,$$
     showing the exact missing boundary-departure term $p_{k0} \sum_i p_{ki} x_i^2 \ge 0$ when $\sum_l p_{kl} < 1$ and verifying positive definiteness via leading principal minors (`Sylvester criterion`) in exact `Fraction` arithmetic!
4. **C-Tightness & Optional Quadratic Covariation Bounds (`Eq. o-cross-XY`, `Eq. wT-delta`, `App. 2nd group`):**
   - Verified the polarization identity $[X,Y]_t = \frac{1}{4}([X+Y]_t - [X-Y]_t)$ and the modulus Cauchy–Schwarz domination $|\sum \Delta M_i \Delta M_j| \le \frac{1}{2}(\sum (\Delta M_i)^2 + \sum (\Delta M_j)^2)$ on exact sampled martingale paths.
- **Certificate SHA-256:** `3238de3ca001ac3f75ad4d67d359a27ad36bbd8a15fa164182dbe585c3a06ef3` (`OVERALL: ALL PASS`, `PY_EXIT=0`, `LEAN_EXIT=0`, `20/20`, `0 Classical.choice`).

# Harvest-Now, Forge-Later: Classical Trust Ends at Removal, Not Adoption (`arXiv:2612.11354`)

- **Cycle:** `#1859` | **Contrib:** `#18370` | **Domain:** `cs.CR` (Cryptography & Post-Quantum Migration Security)
- **Paper:** *Harvest-Now, Forge-Later: Classical Trust Ends at Removal, Not Adoption*, `arXiv:2612.11354`
- **Python Verifier:** [`verify_harvest_now_forge_later_trust.py`](./verify_harvest_now_forge_later_trust.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/HarvestNowForgeLaterTrust.lean`](./lean/HarvestNowForgeLaterTrust.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Effective Trust Removal Horizon (`Eq. Xeff`):** For trust anchor $a$ with quantum-safety adoption vs classical removal state $u_a \in \{0, 1\}$, trust horizon $X_a$, and migration completion time $Y_a$, effective exposure horizon equals $X_{\mathrm{eff},a} = X_a$ ($u_a = 0$, non-updatable) and $\min(X_a, Y_a)$ ($u_a = 1$, updatable).
2. **HNFL Exposure Window & Equivalence (`Eq. w`, `Prop.`):** For CRQC arrival time $Z$ and verifiable cryptographic trust indicator $\tau_a \in [0, 1]$, $W_a(Z) = \mathbf{1}[\tau_a < 1]\max(0, X_{\mathrm{eff},a} - Z)$ obeys $W_a(Z) > 0 \iff X_a > Z \land \tau_a < 1$ ($u_a=0$) and $W_a(Z) > 0 \iff X_a > Z \land Y_a > Z \land \tau_a < 1$ ($u_a=1$).
3. **Uncertainty Bracket Ordering ($[W_a^-, W_a^+]$):** Evaluated across migration window $[Y_a^-, Y_a^+]$, $W_a^- \le W_a \le W_a^+$ partitions anchors cleanly into *definitely exposed* ($W_a^- > 0$), *clear* ($W_a^+ = 0$), and *uncertain* ($W_a^- = 0 < W_a^+$).

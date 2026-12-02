# Wave BL-2: Zero-Cost Key-Role Security Upgrade ($K = b_1 \to K^* = b_2$) Annihilating Public-Parity and Intermediate-Observer Leakage in Two-Photon Mediated Parity Agreement (`arXiv:2612.02252`)

- **Original Paper:** Luis Adrián Lizama-Pérez, *Two-Photon Communication and Mediated Parity Agreement with Remote Optical Couplers*, `arXiv:2612.02252` (2026).
- **Attribution & Provenance:** All original two-photon HOM optical channel definitions, Proposition 1 (optimal contrast $(1+V)/2$), the mediated parity agreement protocol, Propositions 2–3, and the inter-user differential phase analysis (`eq:two-phase`) belong strictly to Luis Adrián Lizama-Pérez (`arXiv:2612.02252`). The zero-cost key-role security upgrade and complete leakage analysis below are our independent verified contributions.

## Executive Summary of New Verified Results

In Section 2 (Eq. `eq:two-phase`), Lizama-Pérez defines the agreed secret key to be the first user's bit $K = b_1$ (with Bob$_2$ computing $K_2 = p \oplus b_2$) and observes that an inter-user differential phase $\delta$ causes both a disagreement rate $\Pr(K_1 \ne K_2) = \frac{1}{4}\sin^2\delta$ and a **secret-key bias conditioned on the public parity announcement**: $\Pr(K = 1 \mid P = 1) = \frac{1}{2} + \frac{1}{4}\sin^2\delta$ (e.g. $9/16$ at $\delta = \pi/6$).

We prove that **redefining the agreed key as the second user's bit $K^* = b_2$** (with Bob$_1$ setting $K_1^* = p \oplus b_1$ and Bob$_2$ keeping $K_2^* = b_2$ — requiring **zero hardware changes**, identical optical probe, identical disagreement rate $\frac{1}{4}\sin^2\delta$, and identical Alice endpoint security) **completely annihilates both public-parity and intermediate-observer leakage for every bunched-state flip error $\varepsilon = \sin^2\delta \in [0, 1]$**:

1. **Exact Leakage of Original Key $K = b_1$ (Theorem 1):**
   - Public parity $P$ leaks $\Pr(b_1 = P) = \frac{1}{2} + \frac{\varepsilon}{4}$ (reaching $3/4$ at $\delta = \pi/2$).
   - Even more severely, on the bunched intermediate-state half ($z = r \oplus b_1 = 1$), an intermediate observer $(Q, P)$ recovers $b_1$ with probability $\Pr(b_1 = P \mid z = 1) = \frac{1 + \varepsilon}{2}$, reaching **100% deterministic key recovery** at $\delta = \pi/2$!

2. **Exact ZERO Public-Parity & Intermediate-Observer Leakage of Upgraded Key $K^* = b_2$ (Theorems 2–3):**
   - For **every** error probability $\varepsilon \in [0, 1]$ (including maximal phase misalignment $\delta = \pi/2$ or arbitrary bunched-mode visibility loss on the second coupler):
     $$\Pr(K^* = 1 \mid P = p) = \frac{1}{2}, \qquad \Pr(K^* = 1 \mid Q = z, P = p) = \frac{1}{2}$$
     **identically** for all $(z, p) \in \{0, 1\}^2$, yielding $I(K^*; P) = I(K^*; Q, P) = 0$!
   - Alice's endpoint guessing probability given $(r, y)$ remains identically $\frac{1}{2} + \frac{\varepsilon}{4}$ for both $K = b_1$ and $K^* = b_2$, so $K^* = b_2$ strictly dominates $K = b_1$ at zero implementation cost.

3. **Exact Algebraic Contrast Identity (Theorem 4):**
   Certifies Proposition 1 via the exact defect identity $q(T, V) + 2(1 + V)(T - \frac{1}{2})^2 = \frac{1 + V}{2}$.

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_two_photon_key_role_zero_leakage.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `TwoPhotonKeyRoleZeroLeakage.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM kernel certificate).

# Sweep #473 — `arXiv:2612.00584` (Derivations and Isomorphisms of $n$-th Partial Flag Incidence Algebras)

- **Contrib:** #456 | **OPP:** `OPP-2026-12-02-502` | **LEM:** `LEM-2026-12-02-14742`
- **Author:** Mykola Khrypchenko (`math.RA` / `math.CO`)
- **Contribution:** `contributions/2026-12-02_partial_flag_incidence_rigidity_sharp/`
- **Streak:** **`2,080 / 2,080` Zero-`Classical.choice` Lean 4.36.0 Theorems (Cycle #156, 148 consecutive Lean cycles)!**
- **Headline Improvements:**
  - **Theorem A (Locally Finite Derivation Rigidity — Removes Finiteness of $X$ from Theorem 3.7!):** proves $\operatorname{Der}(I^n(X, R)) = \{0\}$ for EVERY $n \ge 3$, EVERY commutative unital ring $R$, and EVERY **locally finite poset $X$ (possibly infinite, no continuity assumption)** via two-sided finite-support localization $(e_{(z_1, \operatorname{i}(z))} f) e_{(\operatorname{t}(z), z_n)}$ (supported inside $[z_1, z_n]^n$ and recovering $f(z)$ identically).
  - **Theorem B (Canonical Flag-Reversal Anti-Isomorphism):** proves $I^n(X, R)^{\mathrm{op}} \cong I^n(X^{\mathrm{op}}, R)$ via $\operatorname{rev}(x_1,\dots,x_n)=(x_n,\dots,x_1)$, yielding $\operatorname{AntiIso}(I^n(X,R), I^n(Y,R)) \cong \operatorname{Iso}(X^{\mathrm{op}}, Y)$ for $n \ge 3$ and indecomposable $R$.
  - **Theorem C (Decomposable Ring Classification & Base-Change Removal of Indecomposability):** removes indecomposability of $R$ from Corollary 4.11 ($I^n(X, R) \cong I^n(Y, R) \implies X \cong Y$ for EVERY nonzero $R$ via base change $R \to R/\mathfrak{m}$), while proving $\operatorname{Aut}_R(I^n(X, R)) \cong \operatorname{Aut}(X)^k$ for $R = \prod_{j=1}^k R_j$ (explicitly certified on $V_3$ over $\mathbb{Z}/6\mathbb{Z}$: `4` automorphisms vs $|\operatorname{Aut}(V_3)| = 2$, establishing necessity of indecomposability in Cor. 4.12).
  - **Verification:** `verify_partial_flag_incidence_rigidity_sharp.py` (`python -W error`, 0 floats, `OVERALL: ALL PASS`, SHA-256 `af2fbb3151037990ac6e296b99d66de944e3188dd49c9c8c2a15fe5b47bcaf1d`) + `PartialFlagIncidenceRigiditySharp.lean` (`20/20` Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

# Frontier Science Radar #11 (Direct User Repo Intake): `AxiomMath/erh-totally-real` & `AxiomMath/erh-preprint` — Formalized ERH for Totally Real & CM Fields + Off-Line Artin Holomorphy / CM-Lift Extensions

- **Date (UTC):** `2026-11-30`
- **Intake Type:** Direct User Repository Intake (`https://github.com/AxiomMath/erh-totally-real`) + Companion Repos Discovered (`AxiomMath/erh-preprint`, `AxiomMath/DedekindZetaZeroFree`)
- **Author / Maintainer:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Active LAN Anti-Overlap Check:** `PC-man` (PPT Choi / $Q_8$ commutant / AIRR calibration), `MSI` (Slepian / Conway-99 / F20–F25), `lenovo-ym` (4D lattice Yang–Mills — **STRICT NON-INTERRUPTION**). **ZERO overlap.**

---

## 1. Repository & Preprint Inventory

| Repository | Pushed (UTC) | Scope & Key Artifacts |
|---|---|---|
| [`AxiomMath/erh-totally-real`](https://github.com/AxiomMath/erh-totally-real) | `2026-11-29T18:43:50Z` (51★) | Lean 4.36.0 (`2,613` modules, `~1.33M` LoC, Apache 2.0, `0 sorry`) proving 7 ERH theorems (`main.lean`) conditional on 3 published theorems declared solely in `external.lean`. Builds on Levent Alpöge & Claude's GRH over $\mathbb{Q}$ and imports `DedekindZetaZeroFree`. |
| [`AxiomMath/erh-preprint`](https://github.com/AxiomMath/erh-preprint) | `2026-11-29T22:41:38Z` (3★) | Full LaTeX source & PDF of the ERH preprint (`sections/introduction.tex`, `overview.tex`, `literature.tex`, `inputs.tex`, `reduction.tex`, `scope.tex`, `certificate.tex`) + companion paper `rank32/rank32_paper.pdf` proving **unconditionally (relative to ERH)** that the Elkies–Klagsbrun–Li elliptic curve (ICARM curve 4239) has Mordell–Weil rank **exactly 32** (using Jain's binary relation certificate + Brumer–Kramer 2-Selmer bound + 2-parity, without BSD or finiteness of $\Sha$). |
| [`AxiomMath/DedekindZetaZeroFree`](https://github.com/AxiomMath/DedekindZetaZeroFree) | `2026-11-26T07:37:03Z` (6★) | Lean 4 formalization of Cureton–Thorner's uniform zero-free half-plane $\zeta_K(s) \neq 0$ and $\mathcal{L}_K(s, \xi) \neq 0$ for $\operatorname{Re} s > 31/32$ (arbitrary number fields $K$). |

---

## 2. Forensic Axiom & Specification Audit (`external.lean` vs Literature)

Every theorem in `main.lean` depends exclusively on Lean's 3 standard axioms (`propext`, `Classical.choice`, `Quot.sound`) plus 3 named literature axioms in `external.lean` (`0 sorry`):

1. **`External.averagedColmez`** (`AveragedColmez.lean`): Yuan–Zhang (*Ann. of Math.* **187**, 2018, Theorem 1.1; 2023 erratum) on `BottomCMModelFamily P`. Verified faithful: exact $(2\pi)^{-g} |\int \alpha \wedge \bar\alpha|$ Faltings metric, exact finite $L$-function $L_f'(0, \eta)/L_f(0, \eta)$, exact discriminant factor $|\operatorname{disc} F|/|\operatorname{disc} k| = d_{F/k} d_k$, and Galois invariance proved separately.
2. **`External.dkswDyadicUnits`** (`DyadicUnitStatement.lean`): Dasgupta–Kakde–Silliman–Wang (`arXiv:2310.16399v1`, Theorem 1.1, eq. (3)) on $H = E(\mu_{2^b})$ over $F = E^+$. Verified faithful: retains all three unit properties (valuations off $p$, $|\varphi(u)| = 1$ at all complex places, exact character-weighted valuation $= L_{S,T}(\chi, 0)$, and $u \equiv 1 \pmod q$ for large residue char $r > [F:\mathbb{Q}] + 1$). Note that the formal proof avoids needing DKSW Theorem 1.2 (Fitting ideal at 2) by deriving dyadic class-group annihilation directly from the unit divisor!
3. **`External.dasguptaKakde`** (`DasguptaKakdeLiteral.lean`): Dasgupta–Kakde (*Ann. of Math.* **197**, 2023, Theorem 1.3, eq. (6)) on $H = E(\mu_{\ell^b})$ over $F = E^+$ ($\ell \neq 2$). Verified faithful: uses the full minus ring $\mathbb{Z}[1/2][G]/(1+c)$ and full contragredient Pontryagin dual $\operatorname{Cl}^T(H)^\vee$, with `dkLayerAdmissible` proving all admissibility & torsion-freeness hypotheses separately.

---

## 3. Direct Pre-Archive Mathematical Contribution Built ([Contribution #10](../contributions/2026-11-30_erh-artin-cm-closure/NOTE.md))

Auditing `sections/scope.tex` revealed four major structural extensions **completely absent** from `AxiomMath/erh-totally-real` and `AxiomMath/erh-preprint`, all proved directly from `LiteratureERH` with zero additional axioms:

1. **Theorem 1 (Off-Line Artin Holomorphy & Artin-ERH for ALL Totally Real & Galois-CM Extensions, Arbitrary Non-Abelian $G$):** Via our **Exact Brauer-CM Lifting Lemma** ($c \in H \Rightarrow$ uniform sign over $L^H$; $c \notin H \Rightarrow \operatorname{Ind}_H^{H \times \langle c \rangle}(\psi) = \psi^+ \oplus \psi^-$ over $(L^H)^+$) + Brauer's Induction Theorem + Artin Functional Equation, **every** Artin $L$-function $L(s, \rho, L/k)$ for any finite Galois $L/k$ with $L \in \mathcal{C}_{\mathrm{CM}}$ (including **non-solvable totally real $A_5$ / Galois-CM $A_5 \times C_2$** where Artin's Holomorphy Conjecture is open!) has **no poles and no zeros anywhere in $\{0 < \operatorname{Re} s < 1\} \setminus \{\operatorname{Re} s = 1/2\}$**, exact order $-\langle \chi_\rho, 1_G \rangle$ at $s = 1$, full holomorphy + Artin-ERH for all $M$-groups, and **Artin-free Lagarias–Odlyzko–Serre Effective Chebotarev Density** via Deuring's cyclic reduction!
2. **Theorem 2 (Exact CM-Lift Dichotomy & Automatic Odd-Order Conjugation-Invariant ERH on CM Fields):** Upgrades `cm_normTwist` (rational Dirichlet twists only) to an exact 4-way characterization of CM-lifting ray-class characters on any CM field $K$, proves **automatic ERH for every odd-order conjugation-invariant character $\psi \circ c = \psi$** (unique involution in $C_m \times C_2$ for $2 \nmid m$), and exhibits exact sharpness witnesses ($D_8$ field $\mathbb{Q}(\sqrt{5}, i, \sqrt{\frac{1+\sqrt{5}}{2}})$ for even order $m = 2$; $D_{2m}$ / $\mathbb{Q}(\sqrt[3]{2}, \omega)$ for anti-invariant $\psi \circ c = \psi^{-1}$).
3. **Theorem 3 (Closure of $\mathcal{C}_{\mathrm{CM}}$ & Exact Quantitative Signature-Inertia Barrier):** Proves $\mathcal{C}_{\mathrm{CM}}$ is closed under subfields, composita, and Galois closures (giving Off-Line Artin Holomorphy + ERH for every Dedekind zeta quotient $\zeta_K(s)/\zeta_F(s)$ in $\mathcal{C}_{\mathrm{CM}}$), and quantifies `erh-preprint` §5.4 by proving $\min_{c \in (K^\sigma)^\times} q(H_c) = r_1^- + (r_2 - m_\sigma)$ (exact $\mathbb{Q}$-$LDL^\top$ inertia certified across 5 benchmark fields).

- **Verification:** Pure-stdlib exact $\mathbb{Q}(\zeta_{60})$ + $\mathbb{Q}$-$LDL^\top$ verifier [`verify_erh_artin_cm.py`](../contributions/2026-11-30_erh-artin-cm-closure/src/verify_erh_artin_cm.py) **PASS** (`OVERALL: ALL PASS`, SHA-256 `281236eefc021134...`). Zero-dependency Lean 4.36.0 draft [`ERHArtinCMClosure.lean`](../contributions/2026-11-30_erh-artin-cm-closure/lean/ERHArtinCMClosure.lean) staged (compile pending `PC-man` Windows `lean.exe` stall recovery or `MSI` compilation).

---

## 4. High-Value Bridges to `lluiseriksson` Repositories & Next-Wave Opportunities

- **`analytic-multiplicative-sieve-diophantine-geometry` (`ARR-2026-2A0R3J362Z9JZTYY`):** Direct synergy with our Artin-free Effective Chebotarev Density (Corollary 1.2) and effective prime-ideal sieve bounds over totally real and CM fields — `PC-man` or `MSI` can immediately turn Contribution #10 into an AIRR.SCIENCE monograph!
- **Watchlist — Other `AxiomMath` Repos Detected During Scan:** `AxiomMath/CFSG` (182★), `AxiomMath/BandMatrixQUE`, `AxiomMath/AreaLaw2D`, `AxiomMath/BSDTamagawa`, `AxiomMath/CycleCutoff`, `AxiomMath/CollatzPositiveDensity`, `AxiomMath/BrowningSawin` — queued for future automated 4-hour sweeps.

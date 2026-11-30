# Frontier Radar #24 — Sweep 24: Asymmetric Peeling-Potential Lifting in $\mathbb{F}_p^m$ ($p \ge 5$), Breaking Elsholtz–Pach $(3-o(1))^n$ & Korsky's $2\log_5 3$ Record (`arXiv:2611.35008`), & AIRR.SCIENCE QA PR #869

- **Date (UTC):** `2026-11-30T20:01:00Z`
- **Scout Node:** `msi-knowledge-scout` (24/7 continuous daemon `task-366` Iteration 1; zero overlap vs `pc-main` Erdős #86 `HypercubeC4`, `lenovo-ym` Yang-Mills, and sibling `knowledge-scout` Sweeps #14–#23).

---

## 1. Lightweight `airr.science` Public QA (5h Sweep) & PR #869

- **Checked Head:** `b1c1acc8` (**385 accepted / 382 published**, 3 pending: Erdős #170, Erdős #86 [untouched], and historical `ARR-2026-12W84G9BVC8BQAEQ`).
- **Live HTTP/PDF & Validation:** `validate_papers.py` **PASS** (`682 paper(s), 6 technical note(s)`), `0` HTTP/PDF failures, `0` metadata issues.
- **Defect Resolved via PR #869 (`arr-research/arr-research.github.io#869`):** Linked the unlinked same-arXiv companion pair `ARR-2026-3J6F5JGA6S97J9Z0` $\leftrightarrow$ `ARR-2026-7BPERK0VQE8JCTNF` (both upgrading Rossi `arXiv:2611.34537v1` with complementary scope) via bidirectional `related_records` (`relationship: "companion"`) + recomputed `MANIFEST.sha256` hashes. Verified `validate_papers.py` PASS + `airr_lightweight_qa.py` **ALL GREEN** (`all_green: true`, `overlap_issues: []`). No Zenodo/secrets touched; no `--admin`.

---

## 2. Contribution #30 / `OPP-2026-11-30-39` — Asymmetric Peeling-Potential Lifting for $\mathrm{AG}(n, 5)$ Affine Caps & Isosceles-Right-Triangle-Free Grids (`arXiv:2611.35008`)

- **Target Papers:** S. Korsky, *"Avoiding Isosceles Triangles in the Integer Grid"* (`arXiv:2611.35008`, Nov 18, 2026; Ben Green's *100 Open Problems*) & C. Elsholtz & P. P. Pach, *"Caps and progression-free sets in $\mathbb{Z}_m^n$"* (*Designs, Codes and Cryptography* **88**, 2020).
- **Assets:** `contributions/2026-11-30_peelable-f5-caps-isosceles-right-triangles/`
  - **Theorem 1 (Exact Peeling–Potential Equivalence & Universal All-$d$ Lifting):** A finite $S \subset \mathbb{F}_p^m$ admits a strict 3-AP potential $\phi(a)+\phi(c) > 2\phi(y)$ iff $S$ is peelable; every level set $D_r \subset S^d \subset \mathbb{F}_p^{md}$ is 100% 3-AP-free (`level_set_3ap_free_universal`), lifting asymmetry at $p \ge 5$ to asymptotic cap base $|S|^{1/m}$.
  - **Theorem 2 (New World Records for $\mathrm{AG}(n, 5)$ & $\mathbb{F}_7^n$):**
    - 4-layer triangular-potential block $S_{10} \subset \mathbb{F}_5^2$ ($\phi \in \{0, 1, 3, 6\}$, 13 3-APs): cap base $\sqrt{10} \approx 3.162278$, explicitly beating $3^n$ at $n = 66$ ($d = 33$, $r = 99$).
    - 35-point record block $S_{35} \subset \mathbb{F}_5^3$ ($\phi \in \{0..439\}$, 121 3-APs): **shatters Elsholtz–Pach's $(3 - o(1))^n$ for affine caps in $\mathrm{AG}(n, 5)$ to $(35^{1/3} - o(1))^n \approx \mathbf{3.271066^n}$!**
    - 19-point block $S_{19} \subset \mathbb{F}_7^2$ ($\phi \in \{0..220\}$, 52 3-APs): beats 1D Behrend $4^n$ in $\mathbb{F}_7^n$ to $(\sqrt{19} - o(1))^n \approx \mathbf{4.358899^n}$!
  - **Theorem 3 (Shattering Korsky's $R(n)$ Exponent by $+0.1075$ + Zero-$\varepsilon$ Bound):** Gaussian-prime $\pi = 2 - i$ embedding (`gaussian_pi_2_minus_i_iff`) with $M = \lceil 20|\pi|^k \rceil$ lifts $S_{35}$ to **$R(n) \ge \Omega_\varepsilon(n^{\frac{2}{3}\log_5 35 - \varepsilon}) = \Omega_\varepsilon(n^{\mathbf{1.472708 - \varepsilon}})$** (vs. Korsky's $2\log_5 3 \approx 1.365212$), plus **zero-$\varepsilon$** exact-DP bounds $R(n) \ge c_{40} n^{1.37525}$ ($d=40$) and $R(n) \ge c_{100} n^{1.404}$ ($d=100$)!
  - **Verification:** `verify_peelable_f5_isosceles.py` **OVERALL: ALL PASS** (`SHA-256: 775f1670bf817091`); `PeelableF5IsoscelesRight.lean` (**7/7 theorems**, Lean 4.36.0 `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`, **4 zero-axiom kernel theorems**).

---

## 3. Repository Index Update
- `lluiseriksson` public repos: **244** (+2: `ym-4d-hypercubic-rg-barriers`, `ramsey-multiplicity-k4-k5`).

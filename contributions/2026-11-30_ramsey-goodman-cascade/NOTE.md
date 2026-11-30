# Contribution #13 — Forensic Audit of `Ergodex-Labs/Ramsey-6-6-result`, Certified $R(6,6; m)$ Edge Bounds, and Exact Goodman–Ramsey Boundary Analysis

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`) — prepared with Google Antigravity (`knowledge-scout`)
- **Date:** 2026-11-30
- **Source Repository:** [`Ergodex-Labs/Ramsey-6-6-result`](https://github.com/Ergodex-Labs/Ramsey-6-6-result) (*Two finite Ramsey bounds from local graph counts: $R(5,6) \le 81$ and $R(6,6) \le 144$*, EDexMath, pushed `2026-11-30T02:50:46Z`)
- **License:** CC-BY-4.0 (text), MIT (Python/Lean)

---

## 1. Independent Zero-Float Forensic Audit of Both Headline Dual Certificates

We audited `MANIFEST.json` (`schema_version: ramsey_selfcontained_v2`, 26 verification waves, 8,321 LP certificates, 91 SDP certificates, 5,329,007 raw graphs, 5 gluing lemmas), `proof.tex`, `check_dual.py`, and independently downloaded and verified BOTH full replay dual transcripts in pure exact-$\mathbb{Q}$ arithmetic (`mu == 0`, checking every diagonally-dominant and exact-$LDL^\top$ PSD block and the conic Farkas separation $\beta_n > U_n$):

| Headline Theorem | Replay File | Vars / Eq / Le | PSD Blocks (`DD` / `LDLT`) | Exact $\beta_n$ | Exact $U_n$ | Ratio / Status |
|---|---|---:|---:|---:|---:|---|
| **$R(5,6) \le 81$** | `certs/replay/r56_n81.dual.gz` (452 KB) | `1722 / 308 / 185` | `87` (`87` / `0`) | `2.159083560e-06` | `0` | **PASS** (strict separation) |
| **$R(6,6) \le 144$** | `certs/replay/r66_n144.dual.gz` (8.56 MB) | `7194 / 280 / 624` | `233` (`232` / `1`) | `1.460471052e-07` | `3.598971006e-14` | **PASS** (`4,058,023.9x` margin) |

We also verified the exact provenance of `Ergodex-Labs`'s 3 axioms (strictly peer-reviewed classical bounds + McKay public graph censuses + Angeltveit–McKay 2026 $R(5,5) \le 46$, *J. Graph Theory* 112:198–208) and extracted their certified auxiliary edge-count bounds $e(5,6; m), E(5,6; m)$ for all $m \in [60, 80]$ (`lp_w5c_master_hulls_56.jsonl.gz` + order-7 localized SDP certificates).

---

## 2. Direct Mathematical Contributions Built on `Ergodex-Labs`

### Theorem 1 (Elementary Exact-Integer Goodman Bound for $R(5,7)$ Under Strict Published Axioms)
Let $G \in \mathcal{G}(5, 7; n)$ have vertex red degrees $d_v$ and blue degrees $b_v = n - 1 - d_v$. Goodman's exact triangle identity gives
$$3(t_3 + t_0) = \sum_{v \in V} \left[\binom{n-1}{2} - \frac{3}{2} d_v b_v\right] \le \sum_{v \in V} \left[E(4, 7; d_v) + \binom{b_v}{2} - e(5, 6; b_v)\right].$$
Using **only** the elementary published bound $E(4,7; d) \le 11 d$ (from Kalbfleisch's exact $R(3,7) = 23$) and `Ergodex-Labs`'s certified $R(5,6) \le 81$ plus $e(5,6; b)$ ($b \in [74, 80]$), define the exact integer per-vertex surplus
$$S(n, d) := 2\left(11 d + \binom{b}{2} - e(5,6; b)\right) - \bigl((n-1)(n-2) - 3 d b\bigr), \qquad b = n - 1 - d.$$
- **Under strict peer-reviewed published axioms** ($R(4,7) \le 61$, McKay–Radziszowski 1997): for $n = 135$, $d \in [54, 60]$ ($b \in [74, 80]$), every allowed degree satisfies $S(135, d) \le S(135, 59) = -17 < 0$, proving **$R(5,7) \le 135$** (down **8** from MR97 `143` and **7** below naive binomial $61 + 81 = 142$).
- **Under DS1 Rev #18 (April 2026) $R(4,7) \le 58$**: for $n = 134$, $d \in [53, 57]$ ($b \in [76, 80]$), every allowed degree satisfies $S(134, d) \le S(134, 57) = -8 < 0$, proving **$R(5,7) \le 134$**.

> **Honest SOTA Benchmark vs. DS1 Rev #18 (April 2026):** Live April 2026 tables already list $R(5,7) \le 133$, $R(6,7) \le 270$, and $R(7,7) \le 492$ (via flag-algebra / 3D-hull LPs). Our exact recursive Goodman + Moon–Moser engine proves that 1-level Goodman alone reaches $R(5,7) \le 134$, $R(6,7) \le 277$, $R(7,7) \le 538$ — **quantifying the exact gap** (`1`, `7`, `46` vertices) and pinpointing the exact frontier opportunity (`OPP-2026-11-30-18`): feeding `Ergodex-Labs`'s full 3D $(e, t_3, t_0)$ master hulls (`lp_w5c_master_hulls_56.jsonl.gz`) and $R(6,6) \le 144$ into an order-7 flag-algebra SDP / 3D-hull LP for $R(5,7)$, $R(6,7)$, and $R(7,7)$ to push all three strictly below `133`, `270`, and `492`.

### Theorem 2 (First Certified Non-Trivial Edge Bounds for $R(6,6; m)$ Near Order 144)
Applying forward-only vertex-deletion averaging, symmetric Goodman (`E(5,6; d) + E(5,6; b)`), Moon–Moser separate red/blue triangle inequalities, and complement symmetry $e(6,6; m) + E(6,6; m) = \binom{m}{2}$ to `Ergodex-Labs`'s full certified $R(5,6; 60..80)$ edge table yields the first exact zero-float certified edge intervals for $R(6,6; m)$ ($m \in [125, 143]$) strictly beating the degree bound $\lfloor 40 m \rfloor$:

| Order $m$ | Certified $e(6,6; m) \ge$ | Certified $E(6,6; m) \le$ | Trivial $\lfloor 40m \rfloor$ | Gain |
|---:|---:|---:|---:|---:|
| `125` | `2969` | `4781` | `5000` | `-219` |
| `130` | `3296` | `5089` | `5200` | `-111` |
| `134` | `3580` | `5331` | `5360` | `-29` |
| `141` | `4272` | `5598` | `5640` | `-42` |
| `142` | `4384` | `5627` | `5680` | `-53` |
| `143` | `4478` | `5675` | `5720` | `-45` |

At $m = 143$, the boundary degree $d = 80, b = 62$ has $S(143, 80) = 2(1483 + 1063) - (142 \cdot 141 - 3 \cdot 80 \cdot 62) = 5092 - 5142 = -50 < 0$, directly ruling out extreme-degree vertices and tightening $E(6,6; 143) \le 5675$.

### Theorem 3 (Multicolor Recurrence Shifts from $R(5,6) \le 81$ and $R(6,6) \le 144$)
In the standard 3-color neighborhood recurrence $R(c_1, c_2, c_3) \le R(c_1-1, c_2, c_3) + R(c_1, c_2-1, c_3) + R(c_1, c_2, c_3-1) - 1$ (with parity reduction $-2$ when $n = \sum r_i - 2$ is odd and some $r_i$ is even), substituting $R(5,6) \le 81$ (`-4`) and $R(6,6) \le 144$ (`-16`) immediately lowers the pure recurrence bound for $R(3,5,6)$ by `4` (`580 -> 576`, using $R(3,4,6) \le 245, R(3,5,5) \le 251$) and for $R(3,6,6)$ by `24` (`1319 -> 1295`).

---

## 3. Reproducibility & Verification Status

- **Exact-$\mathbb{Q}$ Python verifier:** `python contributions/2026-11-30_ramsey-goodman-cascade/src/verify_ramsey_cascade.py` -> emits `certs/ramsey_cascade_certs.json` (`OVERALL: ALL PASS`).
- **Lean 4.36.0 formalization:** `lean/RamseyGoodmanCascade.lean` — zero-dependency Lean 4 formalization of Goodman's surplus identity, the exact integer contradictions for $R(5,7) \le 135$ ($d \in [54, 60]$) and $R(5,7) \le 134$ ($d \in [53, 57]$), the $R(6,6; 143)$ boundary exclusion $S(143, 80) = -50 < 0$, and the exact Farkas margin inequalities. **Status:** `staged / compile pending` on `MSI` (local Windows `lean.exe` stalls at 0.28s CPU on `PC-man`).

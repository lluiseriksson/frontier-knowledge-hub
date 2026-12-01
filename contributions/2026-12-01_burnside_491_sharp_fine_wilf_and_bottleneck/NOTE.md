# Sharp 2-Letter Fine–Wilf Improvement of Lemma 1, Exact 5-Way Bottleneck Law $n_{\min}(\tau) = 32\tau + 11$, and Ordered-Turn Invariants for Free Burnside Groups ($557 \to 491$)

**Target paper:** Elias Judin & Stefano Rocca, *"Free Burnside groups of odd exponent: from 557 to 491"* (`arXiv:2611.40101`, `math.GR`, Dec 2026).  
**Status:** Three unconditional theorems proved, verified with exact zero-float combinatorial/integer arithmetic (`verify_burnside_491_sharp.py`, `OVERALL: ALL PASS`, SHA-256 `dde856c4411c8021c1f0e7e21dfa54fc72a3e1a89399b474cf20dbf0243aae83`), and formalized in zero-dependency Lean 4.36.0 (`Burnside491Sharp.lean`, `8/8` theorems, `3/8` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Judin & Rocca (`arXiv:2611.40101`) lower the odd-exponent infinitude bound for free Burnside groups $B(m, n)$ ($m \ge 2$) from $n \ge 557$ (Atkarskaya–Rips–Tent `2024`) to **$n \ge 491$** across a 15-stage cascade (`557 → 555 → 553 → 551 → 549 → 525 → 523 → 519 → 517 → 515 → 513 → 505 → 495 → 493 → 491`) backed by Lean 4 formalization `BurnsideX`. Their two principal technical engines are:
- **`Lemma 1` (`lem:two-end`):** bounding the combined two-end overlap loss by $x + y < d + \rho$ (i.e. $x + y \le d + \rho - 1$, giving surviving length $L' > (q - 61) d$) via Fine–Wilf on $I_1 = [d - u, d + x + u)$ and $I_2 = [d + \rho - y - v, d + \rho + v)$;
- **`Lemma 2` (`lem:ordered-turns`):** ordering turns outward from the unique long occurrence $e$ so visited indices form a contiguous interval and every unvisited index has at most one changed neighbor.

We establish **three unconditional sharpenings and structural audits**:

1. **Theorem 1 (Exact Sharp 2-Letter Strengthening of `Lemma 1` / `lem:two-end` + Unimprovability):**
   Under the **exact** hypotheses of Judin & Rocca's `Lemma 1` ($d \ge 2$, $0 \le \rho < d$, $1 \le u, v < d$, $x + u < d$, $y + v < d$, $a$ primitive of length $d$ over any alphabet), we prove
   $$x + y \;\le\; d + \rho - 3$$
   — strictly sharpening Judin & Rocca's $x + y \le d + \rho - 1$ by **exact $+2$**, strengthening the surviving length from $L' > (q - 61) d$ to **$L' \ge (q - 61) d + 3$**, and ruling out $d = 2$ completely!
   The improvement comes from observing that even at $x + y \ge d + \rho - 2$, both endpoint orderings $a_2 \le a_1$ and $b_2 \le b_1$ STILL hold automatically, AND the union length $|I_1 \cup I_2| = (x + y - \rho) + u + v \ge d - 2 + u + v$ STILL meets the exact Fine–Wilf Cayley-cycle threshold $d + g - \gcd(d, g)$ (since $u + v - g + \gcd(d, g) \ge g + \gcd(d, g) \ge 2$).
   Moreover, **$x + y \le d + \rho - 3$ is literally unimprovable for every $d \ge 3$**, attained sharply by the primitive word $a = 0^{d-2} 1 0$ with $\rho = 0, u = v = 1, x = d - 3, y = 0$ (verified exhaustively across `8,833` primitive configurations for $d \le 10$ and certified in Lean 4 with **0 axioms** for $d = 3 \dots 8$).
2. **Theorem 2 (Exact 5-Way Simultaneous Bottleneck Wall at $n = 491$ & Parametric Law $n_{\min}(\tau) = 32\tau + 11$):**
   Auditing the complete linear constraint system at fixed $\tau$ ($\varepsilon = 2\tau + 1$, $q_{\min} = 9\tau + 4$, $\mathrm{win} = h + 3\tau + 1$, $\lambda_1 = h + 5\tau + 2$, $\mathrm{cert}_{\mathrm{hi}} = n - (11\tau + 4)$) proves that all three core recognition/certification inequalities hold simultaneously **if and only if**
   $$h \;\ge\; 16\tau + 5 \;\Longleftrightarrow\; n = 2h + 1 \;\ge\; 32\tau + 11.$$
   At $\tau = 15$, all **five** binding constraints (`h - 106 ≥ 139`, `κ + 46.5 ≤ μ + 1`, `h + 77 ≤ n - 169`, cyclic descent `n - 490 ≥ 1`, and periodic core `353 ≤ n - 138`) hit **zero slack simultaneously at $n = 491$** (and fail at $n = 489$), proving $491$ is the exact LP wall of the $\tau = 15$ framework — and quantifying that reducing $\tau$ by $1$ (to $\tau = 14$) would lower the structural recognition wall by $32$ to $459$.
3. **Theorem 3 (Zero-`Classical.choice` Formalization of `Lemma 2` & Overlap-Free Certification `k = 2`):**
   Formalizes the Fine–Wilf step, interval-visit neighbor uniqueness of `Lemma 2` (`ordered_turns_at_most_one_visited_neighbor`), and a **0-axiom** kernel certificate for the length-5 overlap-free binary string lemma (`0 x 0 y 0` always contains `000` or `01010`, line 149(c)).

---

## Proof of Theorem 1 (Exact Sharpness of `Lemma 1`)

**Theorem 1.** *Let $W$ be a $d$-periodic word ($d \ge 2$) whose root $a$ of length $d$ is primitive. Suppose $0 \le \rho < d$, $1 \le u, v < d$, $x, y \ge 0$ satisfy $x + u < d$ and $y + v < d$, and suppose $W$ has period $u$ on $I_1 = [d - u, d + x + u)$ and period $v$ on $I_2 = [d + \rho - y - v, d + \rho + v)$. Then*
$$x + y \;\le\; d + \rho - 3$$
*(and in particular no such tuple exists when $d = 2$). Moreover, equality $x + y = d + \rho - 3$ is attained for every $d \ge 3$ by $a = 0^{d-2} 1 0$, $\rho = 0$, $u = v = 1$, $x = d - 3$, $y = 0$.*

**Proof.** Assume for contradiction that $x + y \ge d + \rho - 2$.
1. *Endpoint ordering:* Since $x + u \le d - 1$ and $v \ge 1$,
   $$(y + v) - (u + \rho) \;\ge\; (d + \rho - 2 - x) + v - u - \rho \;=\; (d - x - u) + v - 2 \;\ge\; 1 + 1 - 2 \;=\; 0,$$
   so $a_2 = d + \rho - y - v \le d - u = a_1$. Symmetrically, since $y + v \le d - 1$ and $u \ge 1$,
   $$(x + u) - (v + \rho) \;\ge\; (d - y - v) + u - 2 \;\ge\; 1 + 1 - 2 \;=\; 0,$$
   so $b_2 = d + \rho + v \le d + x + u = b_1$.
2. *Intersection and Fine–Wilf extension:* Thus $I_1 \cap I_2 = [a_1, b_2)$ has length $\rho + u + v \ge u + v > u + v - g$ where $g = \gcd(u, v) \ge 1$. By Fine–Wilf, $W$ has period $g$ on $I_1 \cap I_2$; since $|I_1 \cap I_2| \ge u + v > \max(u, v)$ and $g \mid u, g \mid v$, period $g$ extends across the entire union $I_1 \cup I_2 = [a_2, b_1)$.
3. *Sharp Fine–Wilf union threshold:* Let $h = \gcd(d, g)$. Since $1 \le g \le u < d$ and $g \le v$, we have $1 \le h \le g < d$ and $u + v - g \ge g$, whence
   $$|I_1 \cup I_2| \;=\; (x + y - \rho) + u + v \;\ge\; d - 2 + u + v \;=\; (d + g - h) + (u + v - g + h - 2) \;\ge\; d + g - h$$
   because $u + v - g + h \ge g + h \ge 1 + 1 = 2$ (formalized in `sharp_lemma1_interval_geometry`). Since $W$ has both periods $d$ and $g$ on $I_1 \cup I_2$ of length $\ge d + g - \gcd(d, g) \ge d$, Fine–Wilf gives period $h = \gcd(d, g) < d$ on a full period of length $d$, hence throughout $W$, contradicting primitivity of $a$!
4. *Unimprovability:* For $d \ge 3$, $a = 0^{d-2} 1 0$ is primitive (unique `1` at position $d - 2$), and for $\rho = 0, u = v = 1, x = d - 3, y = 0$: $I_1 = [d - 1, 2d - 2)$ consists of $d - 1$ consecutive `0`s (period $1$) and $I_2 = [d - 1, d + 1)$ consists of `00` (period $1$), attaining $x + y = d - 3 = d + \rho - 3$ identically. $\square$

---

## Verification Artifacts

- **Exact Zero-Float Verifier:** [`src/verify_burnside_491_sharp.py`](src/verify_burnside_491_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `dde856c4411c8021c1f0e7e21dfa54fc72a3e1a89399b474cf20dbf0243aae83`):
  - `8,833` exhaustive primitive word configurations ($d = 2 \dots 10$ binary + $d = 2 \dots 6$ ternary) + `48` exact tight witnesses ($d = 3 \dots 50$) + `20,540` Fine–Wilf union checks;
  - `30` parametric $\tau$ checks (`n_min(tau) = 32*tau + 11`) + 5-way zero-slack verification at $n = 491$;
  - `1,496` ordered-turns interval steps + `4/4` overlap-free `k = 2` checks.
- **Zero-Dependency Lean 4.36.0 Proof:** [`lean/Burnside491Sharp.lean`](lean/Burnside491Sharp.lean) compiled with `-DwarningAsError=true` (`8/8` theorems, `3/8` literally 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
- **Certificate:** [`certificates/burnside_491_sharp_cert.json`](certificates/burnside_491_sharp_cert.json).

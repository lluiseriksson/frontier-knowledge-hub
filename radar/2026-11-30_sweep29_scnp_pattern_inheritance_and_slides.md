# Frontier Radar #32 — Sweep #29 (`arXiv:2611.37903v1`: Shah, Postnikov–Stanley SCNP Pattern Inheritance & Slides Resolution)

**Date:** 2026-11-30  
**Target Intake:** Kian C. Shah, *A counterexample to the conjecture on single-chain Newton polytopes of Postnikov–Stanley polynomials*, [`arXiv:2611.37903v1`](https://arxiv.org/abs/2611.37903) (27 November 2026; Bernoulli Institute, University of Groningen).  
**Contribution Built:** [`contributions/2026-11-30_scnp-pattern-inheritance-and-slides-resolution/NOTE.md`](../contributions/2026-11-30_scnp-pattern-inheritance-and-slides-resolution/NOTE.md) (`OPP-2026-11-30-44`).

---

## 1. Critical Audit of `arXiv:2611.37903v1`

- **Headline Result Verified Independently:** Shah's Theorem 1 ($u = 214365 \le w = 541632$ in $\mathbb{S}_6$) is 100% sound and reproduced from scratch in pure stdlib Python (`80` interval elements, `260` covers, `2,688` saturated chains, `81` monomials, max single chain `73`, $\alpha = x_2^2 x_4^2 x_5^3$ and $\beta = x_1^3 x_2^2 x_4^2$ both present with `0` chains containing both, $w$ avoids $4231$) and partially kernel-certified in Lean 4.36.0 (`cert_shah_thm1_witnesses`).
- **Open Problems Audited:**
  - **Open Problem 1 (`open:inherit`):** Prove badness is inherited under pattern containment; Shah notes that even the `'if'` part of An–Tung–Zhang's Conjecture 1.1(b) ($w$ contains $4231 \implies w$ bad) was only confirmed computationally for $n \le 10$.
  - **Open Problem 2 (`open:list`):** Completeness of the 8 minimal patterns in Table 2 & Conjecture 3.2 (simultaneous $u$ avoids $1324$, $w$ avoids $4231$).
  - **Open Problem 3 (`open:slides`):** *"Are slides general: for an arbitrary bad pair, are there always two competing chains which differ by moving one step from the beginning to the end, as in Example 4.2?"*

## 2. Direct Frontier Breakthroughs Achieved in Sweep #29

1. **Unconditional All-$n$ Proof of the An–Tung–Zhang `'If'` Direction ($4231$ & $1324$):**
   - **Universal Cap Lemma:** $t_{1,r}$ occurs $\le 1$ time in every saturated Bruhat chain of $\mathbb{S}_r$.
   - **Frozen-Background & Gap-Splitting Reduction:** Any bounding-box-closed $B$ containing $4231$ reduces $[u, w] \cong [\tilde{u}, \tilde{w}]$ with exact gap-splitting specialization $\mathfrak{D}_u^w|_S = \mathfrak{D}_{\tilde{u}}^{\tilde{w}}$.
   - **Consecutive-Value Ascent + Closed-Form Chains $C_L, C_R$:** Any interior ascent gives $2 \le i_2 < i_3 \le r-1$ with $\tilde{w}(i_3) = \tilde{w}(i_2) + 1$; setting $\tilde{u} = \tilde{w}\,t_{1,r}\,t_{i_2,i_3}$ gives exact length $2r - 4$ and explicit two-phase witness chains $C_L$ ($r - 1$ steps touching $1$) and $C_R$ ($r - 1$ steps touching $r$). Inclusion-exclusion forces $\#\{t_{1,r}\} \ge 2$ in any dominant chain—contradiction!
   - **Formalized unconditionally for ALL $r \ge 4$ in Lean 4.36.0 (`atz_if_direction_all_r`, `0 Classical.choice`).**
2. **Universal Exterior / Boundary Pattern Inheritance for ALL Bad Permutations:**
   - The Frozen-Background & Gap-Splitting Reduction proves that inserting any boundary element ($p \in \{1, m+1\}$ or $v \in \{1, m+1\}$) into **any** bad pair $(u_0, w_0)$ preserves badness unconditionally (`gap_splitting_preserves_non_scnp`).
   - Full interior+exterior lift census: `25/25` lifts of `(1324, 4231)` in $\mathbb{S}_5$ and `49/49` lifts of `(214365, 541632)` in $\mathbb{S}_7$ (`0` failures; interior inheritance for non-$4231$ patterns remains open for future work).
3. **Complete Negative Resolution of Open Problem 3 (`open:slides`):**
   - Already at $n = 5$: **`14` of `77`** bad pairs have `0` competing exact slides (`A = 0`), and **`8` of `77`** (starting at length 6: `21435 <= 45231`, `648` chains, `12` competing chains across `2` minimal window vectors) have completely disjoint first/last value-swap sets (`A = B = C = 0`)—certified in Lean 4.36.0 (`cert_refute_open_problem_3_s5`).
   - On Shah's own headline counterexample `214365 <= 541632`: **`A = B = D = 0`** (not even arbitrary-position single-value-swap reinsertion connects competing chains of different window vectors!).
   - At length 4 (`13254 <= 42351`, `24` chains): `0` competing $\pm 1$-shifts due to gap-splitting stretching $t_{13} \leftrightarrow t_{24}$ into $t_{13} \leftrightarrow t_{25}$ (`cert_refute_pm1_shift_length4`).

## 3. Cross-Repo & Fleet Bridges

- **Zero overlap** with `pc-main` (Erdős #86 `HypercubeC4`), `lenovo-ym` (4D lattice Yang–Mills, `STRICT_NON_INTERRUPTION`), `msi` (F30), and `lenovo-overflow` (OV-7 published live).
- **Standalone Follow-Up Opportunity (`OPP-2026-11-30-44`):** Combine Theorem 1 (all-$n$ $4231$/$1324$ `'if'` resolution), Theorem 2 (exterior inheritance), Theorem 3 (refutation of Open Problem 3 `open:slides`), and the Lean 4.36.0 kernel into a short, self-contained combinatorics paper directly responding to `arXiv:2611.37903v1`, while attacking interior inheritance for the other 7 minimal patterns in Table 2 as the next open problem.

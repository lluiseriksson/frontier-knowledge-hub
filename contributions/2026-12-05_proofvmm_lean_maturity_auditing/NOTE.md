# Cycle #570 — ProofVMM: Dependency-Propagated Maturity & Compile–Faithfulness Gaps in Lean 4 (`arXiv:2611.37742`)

- **Paper:** *ProofVMM: A Maturity Model for Auditing Lean Proofs*
- **Authors:** Gustas Mickus, Linas Petkevičius (Vilnius University)
- **arXiv ID:** `2611.37742` (`cs.LO`, local source `papers/2611_37742/main.tex`, 637 lines)
- **Domain:** Formal Verification / Proof Auditing / Automated Formalization Lifecycle (`Lean 4`)

## 1. Audited Framework & Mathematical Model

1. **Five Tiers ($L_0$–$L_4$), Four Gates, and the Compile–Faithfulness Gap (`Sec. 2.1–2.3`):**
   - Separates technical proof closure $L_{\mathrm{tech}}(v) \in \{0,\dots,4\}$ from statement-audited credited maturity $L_{\mathrm{cred}}(v) \in \{0,\dots,4\}$ with **Fidelity Deficit** $\Delta(v) = L_{\mathrm{tech}}(v) - L_{\mathrm{cred}}(v)$ (`Eq. 1`).
   - Dependency propagation over finite proof DAGs (`Eqs. 2–3`):
     - `L_tech(v)` implements the weakest-link rule over dependencies (allowing locally closed proofs over open $L_1$ stubs to attain $L_2$).
     - `L_cred(v) = min(L_tech(v), cap(v), min_{u in open_stubs(v)} cap(u))` restricts statement-cap inheritance strictly to *open* transitive dependencies (`L_tech(u) < 3`), ensuring verified $L_3$ helper lemmas cannot falsify a faithful root claim (`Fig. 1`).
2. **Exact Audit Reconciliation of the *Prove2Me* `integer-multiplication-kappa` Campaign (`Sec. 3.1`, `Tab. 2`):**
   - Across `10` missions, sums total entries exactly (`1+19+1+59+77+126+126+3+2+1 = 415` entries, `354` `Proved` = `85.3%`), subtracting the shared `126`-entry (`100` `Proved`) R7/R8 pool leaves `289` distinct entries (`254` `Proved` = `87.9%`).
   - Only `3/10` missions (`R182`, `R154`, `R129` at $\kappa \in \{2^{-182}, 2^{-154}, 2^{-129}\}$) reach $L_{\mathrm{cred}} = 3$, whereas `2/10` (`Round 6`, `PR #62`) are scoped fixed-constant claims capped at $L_{\mathrm{cred}} = 2$ ($\Delta = +1$), `2/10` (`R7`, `R8`) are $L_2$ blueprints with `1` open leaf, and `3/10` (`PR #6453`, `#7000/#7001`, `PR #7113`) are unsupported stronger open targets ($L_{\mathrm{cred}} = 0^*$).
3. **Interactive Trace Diagnostic on PR #6453 (`Sec. 3.2–3.3`, `Tab. 3`, `App. A`):**
   - Reconciles `21` off-critical-path `Proved` theorems (`8 + 7 + 6`) + `1` RAM-only `replay_holds` (`17,926` steps, `1,095` columns, `799` written, `L_tech = 2` on `.olean` OOM), exact threshold $\kappa = 1643507 / 500000000 = 0.003287014$, and the `3` observed failure modes (silent totalisation `(12 : R) ^ (1 / 7) = 1` via $\mathbb{N}$ division `1 // 7 = 0`, scope mismatch, and $1152^2$ mis-indexing where $1152 = 2 \cdot 16 \cdot 36$).

## 2. Verification Artifacts

- `verify_proofvmm_lean_maturity_auditing.py`: Pure-stdlib exact integer/rational verification of ProofVMM DAG propagation (`Eqs. 1–3`) across `Fig. 1a/1b/1c` and synthetic random DAGs (verifying open-stub inheritance & $L_3$-helper immunity), `Prove2Me` `10`-mission matrix reconciliation (`415 -> 289`, `354 -> 254`), `PR #6453` exact rationals & `1152 = 2*16*36` trace bounds, and totalisation trap arithmetic.
- `ProofvmmLeanMaturityAuditing.lean`: Constructive zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).

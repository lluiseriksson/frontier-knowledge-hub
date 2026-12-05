# Sweep #9270 — Counterexample to Kahrs-Smith Lemma 64 and Reopening of RTA-79 (`arXiv:2611.37976`, Cycle #617)

- **Date:** 2026-12-05
- **Paper:** *A counterexample to Lemma 64 of the Kahrs and Smith proof for RTA-79*, `arXiv:2611.37976` (`Term Rewriting Systems, Proof Graphs & Rewriting Foundations`)
- **Contribution:** [#8936 — `contributions/2026-12-05_rta79_proof_graph_counterexample/NOTE.md`](../contributions/2026-12-05_rta79_proof_graph_counterexample/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9300` | **Lemma ID:** `LEM-2026-12-05-333315976`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 22 exhaustive fixed-point, Bell(3)-equivalence consistency, extension-rejection, and repair checks PASS (`FIXED_POINT_DOWNARROW_A`, `CONSISTENCY_INVARIANT_ALL_EQ`, `COMPLETE_NONUNIVERSAL_AND_REPAIR`); Lean 4.36.0 `Rta79ProofGraphCounterexample.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `d65b31d757fad724e2ba68f459230034288ce03474a65645a821de87a7efc34b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Refutation of Kahrs–Smith Lemma 64 & Reopening of RTA-79 (`thm:counterexample`):** On $A=\{c, d(c), d(d(c))\}$ under $R=\{d(x)\to x\}$, $\Downarrow_A=A^2$ is verified across every constructor-compatible equivalence, yet targeted proof graph $\rho=\{(t_1,t_2)\}$ is complete while missing $(t_1, t_0)\in\Downarrow_A$.
**Exact Failure Diagnosis & Same-Carrier Repair (`Section 3–4`):** Identifies the circular fixpoint appeal attempting to derive $t_1\mathrel{\overline{E_\rho}} t_2 \iff t_0\mathrel{E_\rho} t_1$ from $t_1\to t_0$, breaking Lemma 65, Theorem 66, Corollary 67, and Theorems 68–69; lower target chain $t_2\to t_1\to t_0$ restores universality.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 22 exhaustive Python model checks covering least fixed point $\Downarrow_A=A^2$, all $5$ Bell(3) equivalences, and rejection of all $8$ competing extension edges.

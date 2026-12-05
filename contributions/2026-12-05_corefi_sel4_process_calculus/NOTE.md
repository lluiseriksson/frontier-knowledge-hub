# Cycle #547 MILESTONE (9,900 thms) — CoreFi: A Core Calculus for Embedded Systems with Bounded Shared-Memory Channels

- **arXiv:** [`2611.40661`](https://arxiv.org/abs/2611.40661) ([cs.FL] / [cs.OS] / [cs.PL])
- **Authors:** Yan Liu, Alex Potanin (Australian National University)
- **Domain:** Formal Verification / Process Calculi / seL4 MicroKit Embedded Systems
- **Slug:** `corefi_sel4_process_calculus`

## Paper Summary & Audit Notes

Liu & Potanin formalize **CoreFi**, an executable CSP-derived core calculus for single-producer single-consumer (SPSC) embedded systems over bounded shared-memory ring buffers instantiated on **seL4 / MicroKit** and mechanized in **Lean 4**:

1. **Embedded Channel Semantics (`Sec. 3.1`):**
   - Asynchronous channels $c : p_1 \to_m^N p_2$ ($N \ge 1$) use finite FIFO queues $\mathit{Val}^{\le N}$ where $\mathit{enq}(q, v)$ **drops on full** ($|q| = N \implies \mathit{enq}(q, v) = q$, `Loss` transition) rather than blocking senders, while $\mathit{deq}(v \cdot q') = (v, q')$ blocks on empty buffers. Synchronous channels $p_1 \rightarrowtail p_2$ rendezvous only when $p_1.\mathit{pri} < p_2.\mathit{pri}$ (`Chan-Call`).
   - Cohort coherence (`G-Coh`, `Disj`, `Coh`) keeps every component view $\gamma^p = \Gamma|_{C_p}$ aligned with physical slots across `Send`, `Loss`, `Recv`, and `G-Sync`.
2. **Well-Formedness (`Wf1`, `Wf2`) & Two Lean-Surfaced Counterexamples (`Sec. 5.1`):**
   - **Mixed async/sync cycle (`Wf1`):** Receiver-waits alone miss deadlocks! Two processes with async $c_1 : p_2 \to p_1$ and sync $c_2 : p_1 \rightarrowtail p_2$ ($p_1 \triangleq c_1?x \to c_2!m$, $p_2 \triangleq c_2?y \to c_1!n$) deadlock by mixing receiver-wait $p_1 \leadsto p_2$ with sync-sender-wait $p_2 \leadsto p_1$ — a genuine bug caught by the Lean 4 mechanisation over the full rule set.
   - **Unguarded recursion branch (`Wf2`):** Bare recursion variables inside external choice $\mu X.\, \alpha \to (X \extchoice \alpha \to X)$ create non-deterministic after-unfolding transitions unless every choice branch is strictly event-headed with disjoint guards (`\models \neg(b_i \wedge b_j)`).
3. **Preservation, Open-System Deadlock Freedom & Replay Determinism (`Thm. 1–3`):**
   - Every transition preserves $|\Gamma(c)| \le N_c$ (`\Gamma-BufWf`).
   - Under `Wf1` + `Wf2`, every reachable global configuration either admits an enabled transition or waits on an interrupt channel whose sender is the environment (`Thm. 2`; closed systems always step, `Cor. 1`), and every label $\ell \in \Sigma_g$ determines at most one successor (`Thm. 3`).
4. **Canonical Abstracted Local LTS (`alts`) Refinement (`Sec. 6`, `Thm. 4`):**
   - Hides computation events as $\tau$, collapses $\tau^+$ chains (`Collapse`), absorbs only **committed leading** $\tau^*$ chains (`Seq-Pre`/`Seq-G`), and preserves all intermediate states for global interleaving, proving $\zeta \trefines \Interleave_{p \in P} \mathcal{A}_p$ with identical $\Sigma_c$-traces.

## Verification Artifacts

- [`CorefiSel4ProcessCalculus.lean`](CorefiSel4ProcessCalculus.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_corefi_sel4_process_calculus.py`](verify_corefi_sel4_process_calculus.py): Pure-stdlib exact FIFO/LTS simulator (`python3 -W error`, zero floats) testing `enq`/`deq` capacity invariance, mixed async/sync deadlock witness, `Wf1` DAG progress vs closed-system deadlock freedom, `Wf2` label determinism, and leading-only committed `alts` $\Sigma_c$-trace equivalence.

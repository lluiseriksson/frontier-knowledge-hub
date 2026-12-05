# Cycle #573 — Comparative Formal Verification of Six CPU Scheduler Families (`arXiv:2611.37651`)

- **Paper:** *A Comparative Formal Verification Framework for General-Purpose CPU Scheduling in Rocq*
- **Authors:** Arooj Fatima, Saad Saghir Minhas, Adnan Rashid (NUST SEECS & SINES, Islamabad)
- **arXiv ID:** `2611.37651` (`cs.LO`, local source `papers/2611_37651/PaperID_64_CR.tex`, 597 lines)
- **Domain:** Formal Verification / Operating Systems / Verified Scheduling Semantics (`Rocq` / `Lean 4`)

## 1. Audited Architecture, Models & Comparative Proof Patterns

1. **Seven Formal Scheduler Models Across Three Transition Paradigms (`Sec. 3–4`, `Tab. 2`):**
   - **Total deterministic `tick : state -> state`:** `FIFO`, `SJF`, `MLFQ` (multi-level queues + periodic boost), `Stride` (pass counters + stride updates), and `CFS list` (virtual runtime).
   - **Relational nondeterministic `tick : lottery_state -> proc -> Prop`:** `Lottery` scheduling via contiguous prefix-sum ticket intervals over positive ticket allocations.
   - **Optional red-black tree runqueue `tick : cfs_rbt_state -> option (proc * cfs_rbt_state)`:** `CFS r-b` maintaining balance + search-tree ordering invariants.
2. **Headline & Structural Property Matrices (`Sec. 5`, `Tabs. 3–4`):**
   - Formalized batch starvation freedom (`(run (length s.waiting) s).waiting = []` for FIFO/SJF), MLFQ periodic boost queue elevation to the highest priority layer, work conservation, and PID conservation/uniqueness.
3. **Four Reusable Proof Patterns (`Sec. 6`, `Tab. 5`, `Lst. 3`):**
   - `Selection safety`: every chosen process belongs to the runnable set.
   - `Minimum key` (`FIFO`, `SJF`, `Stride`, `CFS list`): selected process minimizes scheduler ordering key across all runnable jobs.
   - `Layered priority` (`MLFQ`): selected job sits at the head of the highest non-empty priority queue.
   - `Ticket interval` (`Lottery`): a draw `d` selects process `i` iff `d in [prefix_i, prefix_{i+1})`, guaranteeing disjoint partition and exact interval length `|I_i| = tickets_i`.

## 2. Verification Artifacts

- `verify_rocq_cpu_schedulers_verification_patterns.py`: Pure-stdlib exact verifier implementing executable transition steps for all core models (`FIFO` batch termination `(run N s).waiting == []`, `SJF` minimum burst, `Stride` minimum pass + stride conservation, `Lottery` disjoint prefix-sum bijection `|I_i| == tickets_i` over every valid draw, `MLFQ` priority-layer invariant + global boost, and `CFS` virtual-runtime sorting parity).
- `RocqCpuSchedulersVerificationPatterns.lean`: Constructive zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).

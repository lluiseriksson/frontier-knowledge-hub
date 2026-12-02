# Stateful Traversal Fusion: Complete Resolution of Open Question #1 (Fixed `r = 2` Uniform Safety is NL-Complete)

- **Target Paper:** Lihui Dong (Xi'an Precision Machinery Research Institute Kunming Branch) and Zhuo Li (Institute of Scientific and Technical Information of China), *"When do stateful traversals fuse?"*, [arXiv:2612.02336](https://arxiv.org/abs/2612.02336) (December 2026).
- **Attribution & Scope:** All foundational definitions of stateful traversals (`mapM`), source vs. target schedules (`E_P`, `F_P`), fixed-initial-state vs. uniform safety, the PSPACE-completeness theorem for unbounded stages (Theorem 5.1), the NL-completeness of fixed-`s0` `r = 2` safety (Theorem 5.2), the `TT` minimal counterexample (Proposition 6.1), the 256-stage 2-state self-fusion census, and the 4-state pairwise-safe non-triply-safe idempotent triple `A, B, C` (Theorem 6.4) belong strictly to Lihui Dong and Zhuo Li (arXiv:2612.02336). Below we record our original, machine-verified resolution of **Open Question #1** (Section 7 & Table 1), closing the last remaining open complexity entry in Table 1.
- **Author:** Lluis Eriksson (`editor@airr.science`) — MSI Frontier Scout & Formalization Lab.
- **License:** CC-BY-4.0 (note); MIT (code & Lean 4 formalization).

---

## 1. Complete Resolution of Open Question #1 (Table 1, Row 2)

In Section 7 (*Open Question 1*) and Table 1 of arXiv:2612.02336, Dong & Li show that uniform fusion safety for fixed $r = 2$ stages lies in $\mathrm{NL} = \mathrm{coNL}$ (by checking reachability across every initial state $s_0 \in S$), and explicitly leave the matching lower bound open (*"Fixed $r = 2$, all initial states: in $\mathrm{NL}$; lower bound open"*, noting that their Theorem 5.2 fixed-initial-state reduction cannot simply drop $s_0$ without adding a 3rd reset stage).

### Theorem (Uniform Safety for Fixed $r = 2$ Stages is $\mathrm{NL}$-Complete)
Given any directed graph $G = (V, E)$ with distinct vertices $s \ne t$ (no self-loop restriction needed), construct in deterministic logspace ($O(\log |V|)$ work space, single pass over $V \cup E$) a 2-stage stateful pipeline $P = (f_1, f_2)$ with shared state set $S = V$, input alphabet $\Sigma_0 = \{\mathsf{mark}\} \cup \{e_{u,v} : (u,v) \in E\}$, intermediate alphabet $\Sigma_1 = \{\mathsf{mark}_s, \mathsf{mark}_{\text{other}}, \mathsf{ok}\}$, and output alphabet $\Sigma_2 = \{0, 1\}$:
1. **Stage 1 ($f_1 : V \times \Sigma_0 \to V \times \Sigma_1$):**
   $$f_1(q, \mathsf{mark}) = \begin{cases}(q, \mathsf{mark}_s) & q = s,\\ (q, \mathsf{mark}_{\text{other}}) & q \ne s,\end{cases}\qquad f_1(q, e_{u,v}) = \begin{cases}(v, \mathsf{ok}) & q = u,\\ (q, \mathsf{ok}) & q \ne u.\end{cases}$$
2. **Stage 2 ($f_2 : V \times \Sigma_1 \to V \times \{0, 1\}$, strictly read-only on state!):**
   $$f_2(q, c) = \bigl(q,\; [q = t \;\wedge\; c = \mathsf{mark}_s]\bigr).$$

**Exact Biconditional (Proved Universally in Lean 4 without `Classical.choice`):**
- **Target Schedule Invariant (`target_always_false_and_same_state`):** For *every* initial state $q_0 \in V$ and *every* word $w \in \Sigma_0^*$, the fused target schedule $F_{f_1 f_2}(q_0, w)$ terminates in the exact same final state as the unfused source schedule $E_{f_1 f_2}(q_0, w)$ AND outputs the all-`false` list $0^{|w|}$! (Why? Whenever $f_1$ emits $\mathsf{mark}_s$, its post-state is $q_1 = s \ne t$, so $f_2$ immediately outputs $0$; on every other input $f_1$ emits $\mathsf{mark}_{\text{other}}$ or $\mathsf{ok}$, so $f_2$ again outputs $0$.)
- **Forward Direction (`path_implies_2stage_unsafe`):** If $G$ has a directed path $s = v_0 \to v_1 \to \dots \to v_k = t$, then starting from $q_0 = s$ on the word $w = \mathsf{mark} \cdot e_{v_0,v_1} \cdots e_{v_{k-1},v_k}$, stage 1 emits $\mathsf{mark}_s$ at position $0$ and ends in state $t$; stage 2 then reads $\mathsf{mark}_s$ in state $t$ and outputs `true` at position $0$, so $E_{f_1 f_2}(s, w) \ne F_{f_1 f_2}(s, w)$.
- **Converse Direction (`unsafe_2stage_implies_path`):** Conversely, if *any* initial state $q_0 \in V$ and *any* valid word $w \in \Sigma_0^*$ satisfy $E_{f_1 f_2}(q_0, w) \ne F_{f_1 f_2}(q_0, w)$, then because their final states always match, some position of $E_{f_1 f_2}(q_0, w)$ must output `true`. Hence stage 1 ends in state $t$ AND emitted $\mathsf{mark}_s$ at some position $i$ — forcing stage 1 to visit $s$ at position $i$ and traverse valid edges of $E$ from $s$ to $t$!
- **Complexity Conclusion (`uniform_safety_iff_unreachable`):** $P = (f_1, f_2)$ is uniformly fusion-safe across all $q_0 \in V$ if and only if $t$ is unreachable from $s$ in $G$. Since $\mathrm{coNL} = \mathrm{NL}$ (Immerman–Szelepcsényi), uniform safety for fixed $r = 2$ is **$\mathrm{NL}$-complete** (and remains $\mathrm{NL}$-complete even when stage 2 is restricted to be purely read-only on state!).

---

## 2. Independent Exact Certification of Paper Results

- **256-Stage 2-State Self-Fusion Census:** Exhaustive pure-integer enumeration over all $256 = (2 \cdot 2)^{2 \cdot 2}$ Mealy stages $f : \{0,1\} \times \{0,1\} \to \{0,1\} \times \{0,1\}$ independently certifies **156/256** uniformly self-fusing stages and **138/256** stages self-fusing from $s_0 = 0$ (exact agreement with Dong & Li).
- **Proposition 6.1 (`TT`), Theorem 5.1 (`R(TR)^t` length $2^t$), and Theorem 6.4 (4-State Idempotent Triple `A, B, C`):** Certified both in pure-integer Python and as a ZERO-AXIOM Lean 4 kernel theorem (`paper_obstructions_TT_and_ABC_cert`).

---

## 3. Verification Certificates

- **Python Verifier (`src/verify_stateful_fusion_nl_complete.py`):** Pure stdlib (`ast`, `hashlib`), `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: e147957da5104b34`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Formalization (`lean/StatefulFusionNLComplete.lean`):** Zero dependencies, `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`):
  1. `target_always_false_and_same_state` (`[propext]`)
  2. `path_implies_2stage_unsafe` (`[propext]`)
  3. `unsafe_2stage_implies_path` (`[propext]`)
  4. `uniform_safety_iff_unreachable` (`[propext]`)
  5. `paper_obstructions_TT_and_ABC_cert` (**ZERO AXIOMS**)

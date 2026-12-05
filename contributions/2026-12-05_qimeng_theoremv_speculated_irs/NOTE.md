# QiMeng-TheoremV: Agentic Theorem Proving with Speculated IRs (arXiv:2611.36857)

- **Paper:** *QiMeng-TheoremV: Agentic Theorem Proving with Speculated IRs for Large-Scale RTL Formal Verification* (Chenrui Cao et al., USTC / ICT CAS)
- **Source inspected:** `main.tex` (`1-78`), `sections/2_methods.tex` (`1-83`), `sections/4_evaluations.tex` (`1-151`)
- **Domain:** Agentic Lean 4 theorem proving, RTL formal verification, intermediate abstraction specs

## Core Mathematical & Agentic Workflow Takeaways

1. **Speculated IR Chain Architecture (`Section 2.1`):**
   - Decomposes wide semantic gaps between cycle-accurate RTL (`DUV`) and high-level `C`/`Sail` specifications (`REF`) into progressive executable equivalence chains $\mathrm{DUV} \equiv \mathrm{IR}_1 \equiv \dots \equiv \mathrm{REF}$.
   - Covers three orthogonal abstraction axes:
     - **State Abstraction** (e.g., lifting redundant quotient digits `(Q, Q_m1)` and carry-save remainder `(ws, wc)` to integer `(W, q)` with radix-4 SRT update $q' = 16 q + 4 d_1 + d_2$),
     - **Temporal Abstraction** (compressing multi-cycle execution into atomic per-instruction steps for `PicoRV32` vs Sail),
     - **Specification Abstraction** (neutral declarative anchor $\mathrm{IR}_{754}$ separating two algorithms).
2. **Propose–Filter–Revise + Hierarchy Preservation (`Sections 2.2–2.3`):**
   - Making every Speculated IR **executable** allows $O(10^6)$-sample differential testing before Lean proving, pruning faulty IEEE-754 flag corner cases (`fma`) and SRT digit-selection factors (`fdiv`) in seconds.
   - Yosys RTLIL lowers ~40 cell types to word-level `BitVec` state machines (`outputs` + `step`) while per-output dependency splitting breaks false combinational loops without flattening module boundaries (cutting `fmul` proving from `13h20m` to `7h58m`).
3. **Empirical Results & Real Hardware Bug Discovery (`Section 4`):**
   - Closes end-to-end equivalence proofs for XiangShan Fudian `fadd`/`fmul`/`fdiv`/`fma` (up to `5,605` theorems / `170,923` LoC), NVIDIA NVDLA `CMAC` (`15,521` theorems), and 38-instruction `PicoRV32` (`2,609` theorems), cutting `fdiv` runtime by `47.6%`.
   - Uncovered a real RISC-V spec violation in `PicoRV32`: `addi x1, x0, 5; fence (rd=1)` erroneously clears `x1 <= 0` because the default write-back fires instead of ignoring reserved `rd`.
4. **Routing Relevance (`pc-main`, `msi`, `lenovo-ym`):**
   - Direct blueprint for multi-agent Lean 4 verification pipelines: executable intermediate lemma witnesses + fast randomized differential falsification before committing heavy proof search, plus exact radix-4 SRT and `FENCE` state-invariant witnesses.

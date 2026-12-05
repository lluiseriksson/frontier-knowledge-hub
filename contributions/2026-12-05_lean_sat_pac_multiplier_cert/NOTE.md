# Cycle #574 — Composing SAT (LRAT) and Algebraic (PAC) Certificates in Lean 4 (`arXiv:2611.37210`)

- **Paper:** *Composing SAT and Algebraic Certificates in Lean for End-to-End Circuit Verification*
- **Authors:** Daniela Kaufmann (TU Wien), Pedro Saccomani (UFMG, Brazil)
- **arXiv ID:** `2611.37210` (`cs.LO`, local source `papers/2611_37210/main.tex`, 1342 lines)
- **Domain:** Formal Verification / Hardware Circuit Verification / Proof Certificates (`Lean 4`, `PAC`, `LRAT`)

## 1. Core Proof Obligations & Certificates Audited

1. **Five-Obligation Decomposition (`Sec. 3.1`, `Prop. prop:decomp`, `Lem. 1–2`):**
   - Links an untrusted C++ verifier (`AMulet2` or `TalisMan2` + `CaDiCaL`) and a parsed input AIGER circuit $C$ into a single Lean 4 multiplier theorem via five obligations `(O1)–(O5)`:
     - `(O1) Circuit`: $C$ and certificate circuit $D$ share primary inputs, operand bits, and output bits (discharged via AIGER parser when $D=C$, prefix-agreement in `TalisMan2`, or aligned-gate miter **F1** in `AMulet2`).
     - `(O2) Axioms`: all PAC axioms vanish under every circuit valuation (`Lem. lem:circax` for gates $g - \ell_1\ell_2$, modulus $2^{2n}$, and **F2** for guessed linear relations in `TalisMan2`).
     - `(O3) Validity`: reflective PAC checker validates steps modulo $x^2 = x$ (`Thm. thm:relsound`).
     - `(O4) Target`: $t(\Pi) \equiv P_D$ (or $P_{\mathrm{TM}}$ via partial-product gates $t_{kl} = a_k \land b_l$).
     - `(O5) Lifting` (`Lem. lem:lift`): $|\delta| = |S_D(i) - A_D(i)B_D(i)| < 2^{2n}$ lifts mod-$2^{2n}$ zero evaluation to exact integer multiplication equality $S_D(i) = A_D(i) \cdot B_D(i)$.
2. **One-SID / Shared-Variable Miter & Guessed Linear Relation Bridges (`Sec. 3.2–4.2`, `Prop. prop:bridge`):**
   - `AMulet2` (`Adder Substitution`): replaces only the final-stage adder in $\Cr$ via a faithful gate alignment $\alpha$, building shared-variable CNF $F(C,\Cr,\alpha)$ checked once by `bv_decide`'s `verifyCert`.
   - `TalisMan2` (`Guess-and-Prove`): proves each linear relation $p$ (such as full-adder relation $2c + u - x - y - z = 0$) from a small local gate subset $K$ via Tseitin CNF $G(K,p)$.
3. **64-Bit AOKI Benchmark Coverage (`Sec. 6`):**
   - Certifies all `192` AOKI 64-bit multiplier designs under both methods (`AMulet2`: `144` substituted + `48` direct, max `5.0 GB` Lean RAM; `TalisMan2`: up to `44,031` guessed linear relations, `<= 16,997` used per theorem, max `4.9 GB` Lean RAM).

## 2. Verification Artifacts

- `verify_lean_sat_pac_multiplier_cert.py`: Pure-stdlib exact verifier testing AIG gate polynomials & full-adder relation `2c + u - x - y - z = 0`, exhaustive 2-bit & 3-bit AIGER multiplier + substituted-adder faithful alignment equivalence (`Prop. 1` + `Lem. 3`), PAC ideal reduction mod $x^2=x$, exact $(2^n-1)^2 < 2^{2n}$ lifting (`Lem. 2`) for $n=1..64$, and AOKI `192`-benchmark partitions.
- `LeanSatPacMultiplierCert.lean`: Constructive zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).

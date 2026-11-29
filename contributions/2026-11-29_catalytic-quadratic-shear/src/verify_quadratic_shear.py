#!/usr/bin/env python3
"""
Exact zero-float generator & independent symbolic/finite-field verifier for:
  "Quadratic-Shear Passive Catalytic Register Programs Achieving the Full
   log_13(8) Matrix-Powering Exponent at Zero Register Overhead Theta(m^4)"

Directly extends:
  - A. Vinciguerra (arXiv:2609.18692, Sept 2026), Theorem 2.3 & Theorem 5.2
  - A. S. Donahue (0thernes/catalytic-register-frontiers v1.1.0, 2026-11-27),
    Corollary `cor:matpow` & Theorem `T3`

Key Discovery:
  Donahue's `prog8_x13` used a degree-6 shear (`v <- v + c*u^6`), forcing
  `3m^2 + C(m^2+5, 6) = Theta(m^12)` scalar registers in Vinciguerra's Section 4.4
  homogeneous matrix-powering lift, leading Donahue to declare `prog5_x7`
  (`log_7 5 ≈ 0.827087`) the strict Pareto winner at `Theta(m^4)` scalars.

  Using the Thue-Morse quadratic annihilator `a = [+1, -1, -1, +1, -1, +1, +1, -1]`
  (all +-1 coefficients!) on shifts `[0, 1, 2, 3, 4, 5, 6, 7]` (and likewise
  quadratic-shear annihilators for t = 6, 7), we construct explicit PURE QUADRATIC
  SHEAR (`d = 2`, `v <- v + c*u^2` ONLY) 3-register passive programs:
    * `quad_prog6_x9`:  t = 6 accesses, d = 2, D = 9   (log_9 6  ≈ 0.815465)
    * `quad_prog7_x11`: t = 7 accesses, d = 2, D = 11  (log_11 7 ≈ 0.811508)
    * `quad_prog8_x13`: t = 8 accesses, d = 2, D = 13  (log_13 8 ≈ 0.810714)

  Every `addWorkV` has degree 2 and every `addOut` is weighted-homogeneous of degree
  `2t - 3` (wt(u) = 1, wt(v) = 2), slashing matrix-powering scalar registers at the
  world-record `O(N^{log_13 8})` exponent from `Theta(m^12)` down to the EXACT
  zero-overhead quadratic count `3m^2 + C(m^2+1, 2) = 2m^2 + C(m^2+2, 2) - 1 = Theta(m^4)`!

Pure Python 3.10+ standard library ONLY. ZERO floating-point arithmetic is used.
"""

from __future__ import annotations

import hashlib
import json
import math
import random
import sys
from fractions import Fraction
from pathlib import Path

OK = True
CERTS: list[dict] = []

PRIMES = [
    1000000007, 1000000009, 1000000021, 1000000033, 1000000087, 1000000093,
    1000000097, 1000000103, 1000000123, 1000000181, 1000000207, 1000000223,
]


def record_cert(cert_id: str, passed: bool, details: dict) -> None:
    global OK
    if not passed:
        OK = False
    payload = {"id": cert_id, "passed": passed, "details": details}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    payload["sha256"] = digest
    CERTS.append(payload)
    print(f"  [{'PASS' if passed else 'FAIL'}] {cert_id} (sha256={digest[:16]}...)")


# ---------------------------------------------------------------------------
# Exact sparse trivariate integer polynomial arithmetic in Z[x, u, v]
# Monomial key = (deg_x, deg_u, deg_v)
# ---------------------------------------------------------------------------

def p_add(a: dict, b: dict, scale: int = 1) -> dict:
    res = dict(a)
    for m, v in b.items():
        nv = res.get(m, 0) + scale * v
        if nv:
            res[m] = nv
        elif m in res:
            del res[m]
    return res


def p_mul(a: dict, b: dict) -> dict:
    res: dict = {}
    for (x1, u1, v1), c1 in a.items():
        for (x2, u2, v2), c2 in b.items():
            m = (x1 + x2, u1 + u2, v1 + v2)
            res[m] = res.get(m, 0) + c1 * c2
    return {m: c for m, c in res.items() if c}


def p_pow(a: dict, n: int) -> dict:
    res = {(0, 0, 0): 1}
    base = a
    while n > 0:
        if n & 1:
            res = p_mul(res, base)
        base = p_mul(base, base)
        n >>= 1
    return res


# ---------------------------------------------------------------------------
# Exact CRT linear solver (verified over Z)
# ---------------------------------------------------------------------------

def solve_mod_square(A_rows: list[list[int]], b_vec: list[int], p: int) -> list[int] | None:
    n = len(b_vec)
    M = [[v % p for v in row] + [b_vec[i] % p] for i, row in enumerate(A_rows)]
    for col in range(n):
        piv = next((i for i in range(col, n) if M[i][col]), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], p - 2, p)
        row_c = M[col]
        for j in range(col, n + 1):
            row_c[j] = row_c[j] * inv % p
        for i in range(n):
            if i != col and M[i][col]:
                f = M[i][col]
                row_i = M[i]
                for j in range(col, n + 1):
                    row_i[j] = (row_i[j] - f * row_c[j]) % p
    return [M[i][n] for i in range(n)]


def rat_recon(a: int, m: int) -> Fraction | None:
    a %= m
    if a == 0:
        return Fraction(0, 1)
    r0, r1 = m, a
    t0, t1 = 0, 1
    bound = math.isqrt(m // 2)
    while r1 > bound:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        t0, t1 = t1, t0 - q * t1
    if t1 < 0:
        r1, t1 = -r1, -t1
    if t1 <= bound and math.gcd(abs(r1), t1) == 1:
        return Fraction(r1, t1)
    return None


def solve_program(shifts: list[int], a_weights: list[int], D: int) -> tuple[int, list[tuple]]:
    """
    Synthesize a literal Pass3Instr program list:
      ('addOut', [(a, b, coeff), ...])
      ('addWorkV', coeff, 2)
      ('addInputU', alpha)
    starting at shift shifts[0] == 0 and returning cleanly to shift 0 in len(shifts) accesses.
    """
    t = len(shifts)
    assert shifts[0] == 0, "Program must start at u = u0 (shift 0)"
    for j in range(3):
        assert sum(a_weights[k] * (shifts[k] ** j) for k in range(t)) == 0

    u_polys = [{(0, 1, 0): 1, (1, 0, 0): s} if s else {(0, 1, 0): 1} for s in shifts]
    v0 = {(0, 0, 1): 1}
    Deltas, acc = [], {}
    for k in range(t):
        Deltas.append(acc)
        acc = p_add(acc, p_pow(u_polys[k], 2), a_weights[k])
        Deltas.append(acc)
    assert not acc

    # Deduplicate reachable (shift, Delta) states
    states, seen = [], set()
    for k in range(t):
        for tag, Dlt in [("pre", Deltas[2 * k]), ("post", Deltas[2 * k + 1])]:
            key = (shifts[k], tuple(sorted(Dlt.items())))
            if key not in seen:
                seen.add(key)
                states.append((k, tag, u_polys[k], p_add(v0, Dlt)))

    cols, meta = [], []
    for k, tag, uk, vk in states:
        for b in range(0, D // 2 + 1):
            a = D - 2 * b
            cols.append(p_mul(p_pow(uk, a), p_pow(vk, b)))
            meta.append((k, tag, a, b))

    monoms = sorted({m for c in cols for m in c})
    m_idx = {m: i for i, m in enumerate(monoms)}
    tgt_row = m_idx[(D, 0, 0)]

    p0 = PRIMES[0]
    basis: dict[int, dict[int, int]] = {}
    indep_cols: list[int] = []
    for j, col in enumerate(cols):
        cur = {m_idx[m]: v % p0 for m, v in col.items() if v % p0}
        while cur:
            piv = max(cur.keys())
            if piv in basis:
                f = cur[piv]
                for r, v in basis[piv].items():
                    nv = (cur.get(r, 0) - f * v) % p0
                    if nv:
                        cur[r] = nv
                    elif r in cur:
                        del cur[r]
            else:
                inv = pow(cur[piv], p0 - 2, p0)
                basis[piv] = {r: v * inv % p0 for r, v in cur.items()}
                indep_cols.append(j)
                break

    piv_rows = sorted(basis.keys())
    kdim = len(indep_cols)
    A_rows = [[cols[j_orig].get(monoms[r], 0) for j_orig in indep_cols] for r in piv_rows]
    b_vec = [1 if r == tgt_row else 0 for r in piv_rows]

    M = 1
    crt_vec = [0] * kdim
    int_sol = None
    den = 1
    for p in PRIMES:
        sol_p = solve_mod_square(A_rows, b_vec, p)
        if sol_p is None:
            continue
        if M == 1:
            crt_vec = sol_p
            M = p
        else:
            invM = pow(M % p, p - 2, p)
            for i in range(kdim):
                delta = ((sol_p[i] - crt_vec[i]) % p) * invM % p
                crt_vec[i] += M * delta
            M *= p
        rats = [rat_recon(v, M) for v in crt_vec]
        if all(r is not None for r in rats):
            den = 1
            for r in rats:
                den = math.lcm(den, r.denominator)
            cand = [int(r * den) for r in rats]
            g = 0
            for v in cand:
                g = math.gcd(g, abs(v))
            if g > 1:
                cand = [v // g for v in cand]
                den //= g
            chk: dict = {}
            for i_loc, coeff in enumerate(cand):
                if coeff:
                    chk = p_add(chk, cols[indep_cols[i_loc]], coeff)
            if chk == {(D, 0, 0): den}:
                int_sol = cand
                break
    assert int_sol is not None, f"Exact solver failed for D={D}"

    # Group addOut terms by (k, tag)
    grouped: dict[tuple[int, str], list[tuple[int, int, int]]] = {}
    for i_loc, coeff in enumerate(int_sol):
        if coeff:
            k, tag, a, b = meta[indep_cols[i_loc]]
            grouped.setdefault((k, tag), []).append((a, b, coeff))

    # Emit literal Pass3Instr sequence:
    # For k = 0..t-1:
    #   if (k, 'pre') in grouped -> addOut
    #   if a_weights[k] != 0     -> addWorkV(a_weights[k], 2)
    #   if (k, 'post') in grouped -> addOut
    #   alpha = shifts[(k+1) % t] - shifts[k]
    #   addInputU(alpha)
    prog: list[tuple] = []
    for k in range(t):
        if (k, "pre") in grouped:
            prog.append(("addOut", sorted(grouped[(k, "pre")])))
        if a_weights[k] != 0:
            prog.append(("addWorkV", a_weights[k], 2))
        if (k, "post") in grouped:
            prog.append(("addOut", sorted(grouped[(k, "post")])))
        nxt = shifts[(k + 1) % t]
        prog.append(("addInputU", nxt - shifts[k]))
    return den, prog


# ---------------------------------------------------------------------------
# Independent Symbolic & Finite-Field Executors
# ---------------------------------------------------------------------------

def exec_symbolic(prog: list[tuple]) -> tuple[dict, dict, dict]:
    """Execute a literal Pass3Instr program symbolically over Z[x, u, v]."""
    O: dict = {}
    u: dict = {(0, 1, 0): 1}
    v: dict = {(0, 0, 1): 1}
    x: dict = {(1, 0, 0): 1}
    for instr in prog:
        op = instr[0]
        if op == "addOut":
            for a, b, c in instr[1]:
                O = p_add(O, p_mul(p_pow(u, a), p_pow(v, b)), c)
        elif op == "addWorkV":
            _, c, d = instr
            v = p_add(v, p_pow(u, d), c)
        elif op == "addInputU":
            _, alpha = instr
            u = p_add(u, x, alpha)
        else:
            raise ValueError(f"Unknown op {op}")
    return O, u, v


def exec_mod_p(prog: list[tuple], x_val: int, o_val: int, u_val: int, v_val: int, scale: int, p: int) -> tuple[int, int, int]:
    """Execute scaled monic program literally in GF(p)."""
    O, u, v = o_val % p, u_val % p, v_val % p
    x = x_val % p
    for instr in prog:
        op = instr[0]
        if op == "addOut":
            for a, b, c in instr[1]:
                O = (O + (scale * c % p) * pow(u, a, p) % p * pow(v, b, p)) % p
        elif op == "addWorkV":
            _, c, d = instr
            v = (v + c * pow(u, d, p)) % p
        elif op == "addInputU":
            _, alpha = instr
            u = (u + alpha * x) % p
    return O, u, v


def emit_lean_prog(name: str, prog: list[tuple]) -> str:
    lines = [f"def {name} : List Pass3Instr := ["]
    for idx, instr in enumerate(prog):
        comma = "," if idx + 1 < len(prog) else ""
        op = instr[0]
        if op == "addOut":
            terms_str = ", ".join(f"({a}, {b}, ({c} : Int))" for a, b, c in instr[1])
            lines.append(f"  .addOut [{terms_str}]{comma}")
        elif op == "addWorkV":
            _, c, d = instr
            lines.append(f"  .addWorkV ({c} : Int) {d}{comma}")
        elif op == "addInputU":
            _, alpha = instr
            lines.append(f"  .addInputU ({alpha} : Int){comma}")
    lines.append("]")
    return "\n".join(lines)


def main() -> None:
    print("=== Synthesizing & Verifying Quadratic-Shear (d = 2) 3-Register Programs ===\n")

    specs = [
        ("quad_prog6_x9",  6,  9, [0, 1, 2, 3, 4, 5],          [1, -1, -2, 2, 1, -1]),
        ("quad_prog7_x11", 7, 11, [0, 1, 2, 3, 4, 5, 6],       [1, -2, 1, -2, 5, -4, 1]),
        ("quad_prog8_x13", 8, 13, [0, 1, 2, 3, 4, 5, 6, 7],    [1, -1, -1, 1, -1, 1, 1, -1]),
    ]

    lean_blocks = [
        "/-! Auto-generated exact integer literals for quadratic-shear (d = 2) 3-register programs. -/",
        "",
    ]

    rng = random.Random(20261129)
    test_primes = [101, 1009, 65537, 1000003]

    for name, t, D, shifts, a_weights in specs:
        den, prog = solve_program(shifts, a_weights, D)

        # 1. Structural audit: exact access count, strictly d = 2 shears, weighted homogeneity a + 2b == D
        accesses = sum(1 for ins in prog if ins[0] == "addInputU")
        shears_all_d2 = all(ins[2] == 2 for ins in prog if ins[0] == "addWorkV")
        homog_ok = all(
            a + 2 * b == D
            for ins in prog if ins[0] == "addOut"
            for (a, b, _c) in ins[1]
        )
        max_b = max(b for ins in prog if ins[0] == "addOut" for (_a, b, _c) in ins[1])
        total_out_terms = sum(len(ins[1]) for ins in prog if ins[0] == "addOut")

        # 2. Independent exact symbolic execution over Z[x, u, v]
        O_sym, u_sym, v_sym = exec_symbolic(prog)
        sym_clean = (
            u_sym == {(0, 1, 0): 1}
            and v_sym == {(0, 0, 1): 1}
            and O_sym == {(D, 0, 0): den}
        )

        # 3. Independent literal GF(p) execution checks (20 random tuples per good prime)
        gfp_ok = True
        tested_p = []
        for p in test_primes:
            if den % p == 0:
                continue
            tested_p.append(p)
            inv_den = pow(den % p, p - 2, p)
            for _ in range(20):
                xv, ov, uv, vv = [rng.randrange(p) for _ in range(4)]
                o2, u2, v2 = exec_mod_p(prog, xv, ov, uv, vv, inv_den, p)
                if not (u2 == uv and v2 == vv and o2 == (ov + pow(xv, D, p)) % p):
                    gfp_ok = False

        ok = (accesses == t) and shears_all_d2 and homog_ok and sym_clean and gfp_ok
        record_cert(f"CERT-{name.upper()}", ok, {
            "program": name,
            "accesses": accesses,
            "degree": D,
            "shear_degree": 2,
            "all_shears_quadratic": shears_all_d2,
            "weighted_homogeneous_deg_D": homog_ok,
            "max_v_degree_in_addOut": max_b,
            "nonzero_addOut_terms": total_out_terms,
            "scaling_integer_D_t": str(den),
            "scaling_digits": len(str(den)),
            "symbolic_Z_clean": sym_clean,
            "gfp_monic_tested_primes": tested_p,
            "gfp_all_pass": gfp_ok,
        })
        lean_blocks.append(f"def {name}_scale : Int := {den}")
        lean_blocks.append(emit_lean_prog(name, prog))
        lean_blocks.append("")

    # 4. Exact integer proofs of exponent ordering and Theta(m^8) register savings
    # log_13(8) < log_11(7) < log_9(6) < log_7(5) < log_5(4)
    # Exact integer power witnesses via rational separators:
    #   log_13(8) < 30/37 < log_11(7) < 13/16 < log_9(6) < 9/11 < log_7(5) < 5/6 < log_5(4)
    exp_chain_ok = (
        8 ** 37 < 13 ** 30
        and 11 ** 30 < 7 ** 37
        and 7 ** 16 < 11 ** 13
        and 9 ** 13 < 6 ** 16
        and 6 ** 11 < 9 ** 9
        and 7 ** 9 < 5 ** 11
        and 5 ** 6 < 7 ** 5
        and 5 ** 5 < 4 ** 6
    )
    # Register count comparison for matrix size m = 2..16:
    # Our quadratic-shear d=2 count: 3*m^2 + C(m^2 + 1, 2) = 2*m^2 + C(m^2 + 2, 2) - 1
    # Donahue sextic-shear d=6 count: 3*m^2 + C(m^2 + 5, 6)
    reg_table = []
    reg_ok = True
    for m in [2, 3, 4, 8, 16]:
        b = m * m
        ours = 3 * b + math.comb(b + 1, 2)
        ours_alt = 2 * b + math.comb(b + 2, 2) - 1
        donahue_d6 = 3 * b + math.comb(b + 5, 6)
        reg_ok &= (ours == ours_alt) and (ours < donahue_d6)
        reg_table.append({
            "m": m,
            "quad_d2_scalars": ours,
            "donahue_d6_scalars": donahue_d6,
            "reduction_factor_floor": donahue_d6 // ours,
        })
    record_cert("CERT-EXPONENT-AND-REGISTER-DOMINANCE", exp_chain_ok and reg_ok, {
        "strict_exponent_chain_exact_nat": exp_chain_ok,
        "matrix_powering_register_savings": reg_table,
    })

    # Write certificates & Lean data snippet
    root = Path(__file__).resolve().parent.parent
    cert_path = root / "certs" / "quadratic_shear_certs.json"
    cert_path.write_text(json.dumps({"all_passed": OK, "certificates": CERTS}, indent=2), encoding="utf-8")
    data_path = root / "lean" / "ProgramLiterals.txt"
    data_path.write_text("\n".join(lean_blocks), encoding="utf-8")
    print(f"\nWrote {len(CERTS)} SHA-256 certificates to {cert_path}")
    print(f"Wrote exact Lean literals to {data_path}")
    print("OVERALL:", "ALL PASS" if OK else "FAILED")
    sys.exit(0 if OK else 1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Exact zero-float integer/GF(2) verification script for Cycle #416 (arXiv:2611.38941):
"Boolean Derivative Certificates and Maximal ANF Terms" (Nicholas Smirnov).

Verifies exhaustively over all 2^n truth-table assignments:
1. Proposition prop:deriv-formula & Theorem thm:correspondence:
   - Exact F_2 Mobius inversion c_T = XOR_{R subseteq T} f(1_R) reconstructs f(x) identically.
   - Subcube-parity Boolean derivative D_S f(b) = XOR_{u in {0,1}^S} f(b,u) matches the
     ANF projection XOR_{T supseteq S} c_T prod_{i in T - S} x_i pointwise for ALL (S, b).
   - D_S f === 1 (identically 1) IF AND ONLY IF S is inclusion-maximal in supp(f).
2. Proposition prop:finite & Section 5 Examples:
   - Constant 0 and constant 1 yield finite-certificate set = empty (Delta_partial = inf).
   - Linear (x0 ^ x2 ^ x3) -> Delta=1; MAJ3 (x0x1 ^ x0x2 ^ x1x2) -> c_123=0, Delta=2;
     pure conjunction -> Delta=k; mixed non-maximal polynomial x0x1 ^ x0x1x2 -> max supp {0,1,2}.
3. Theorem thm:conp fixed-K TAUT -> BCD_K reduction gadget f(x_1..x_K, y_1..y_m) = prod(X)*psi(y):
   - Verified on K=2, m=2 (n=4): when psi is tautology, X is the unique <=K certificate (Delta=K);
     when psi is non-tautology, NO subset S with 0 < |S| <= K satisfies D_S f === 1 (Delta > K).
4. Theorem thm:np k=n SAT -> nonconstancy gadget f(y, z) = z * phi(y):
   - Satisfiable phi gives Delta_partial(f) <= n; unsatisfiable phi gives supp(f)=empty (Delta=inf).
"""

import hashlib
import json
from pathlib import Path


def popcount(x):
    return bin(x).count("1")


def anf_mobius_coeffs(truth_table, n):
    """F_2 Mobius transform: c_T = XOR_{R subseteq T} f(R)."""
    c = list(truth_table)
    for i in range(n):
        step = 1 << i
        for mask in range(1 << n):
            if mask & step:
                c[mask] ^= c[mask ^ step]
    return c


def eval_anf(coeffs, x, n):
    acc = 0
    for T in range(1 << n):
        if coeffs[T] and ((T & x) == T):
            acc ^= 1
    return acc


def subcube_derivative(truth_table, S, b_fixed, n):
    """D_S f(b) = XOR_{u subseteq S} f(b_outside_S | u)."""
    acc = 0
    u = S
    while True:
        x = (b_fixed & (~S & ((1 << n) - 1))) | u
        acc ^= truth_table[x]
        if u == 0:
            break
        u = (u - 1) & S
    return acc


def anf_projected_derivative(coeffs, S, x_full, n):
    """Prop prop:deriv-formula RHS: XOR_{T supseteq S} c_T prod_{i in T - S} x_i."""
    acc = 0
    rem_mask = x_full & (~S & ((1 << n) - 1))
    for T in range(1 << n):
        if coeffs[T] and ((T & S) == S):
            rest = T & (~S & ((1 << n) - 1))
            if (rest & rem_mask) == rest:
                acc ^= 1
    return acc


def verify_function(label, n, fn):
    tt = [fn(x) & 1 for x in range(1 << n)]
    coeffs = anf_mobius_coeffs(tt, n)
    # 1. ANF exact reconstruction check
    for x in range(1 << n):
        assert eval_anf(coeffs, x, n) == tt[x]

    supp = {T for T in range(1 << n) if coeffs[T] == 1}
    maximal_supp = {
        T for T in supp
        if not any(Tp != T and ((Tp & T) == T) for Tp in supp)
    }

    const_one_certs = set()
    for S in range(1 << n):
        all_one = True
        # Check all base vectors x (D_S f depends only on bits outside S, test all 2^n x!)
        for x in range(1 << n):
            d_sub = subcube_derivative(tt, S, x, n)
            d_anf = anf_projected_derivative(coeffs, S, x, n)
            assert d_sub == d_anf
            if d_sub == 0:
                all_one = False
        if all_one:
            const_one_certs.add(S)

    # Theorem thm:correspondence: D_S f === 1 iff S in maximal_supp
    assert const_one_certs == maximal_supp

    nonempty_certs = {S for S in const_one_certs if S != 0}
    delta = min((popcount(S) for S in nonempty_certs), default=None)
    return {
        "label": label,
        "n": n,
        "supp_size": len(supp),
        "maximal_supp": sorted(maximal_supp),
        "nonempty_certs": sorted(nonempty_certs),
        "delta_partial": delta,
    }


def main():
    # Check 1 & 2: Benchmarks covering Sec 3, Prop 4 (const 0/1), and Sec 5 Examples
    fn_specs = [
        ("const_0", 3, lambda x: 0),
        ("const_1", 3, lambda x: 1),
        ("linear_x0_xor_x2", 3, lambda x: (x & 1) ^ ((x >> 2) & 1)),
        ("and_3", 3, lambda x: 1 if x == 7 else 0),
        ("maj_3", 3, lambda x: 1 if popcount(x) >= 2 else 0),
        ("or_3", 3, lambda x: 1 if x != 0 else 0),
        ("mixed_nonmax_x01_xor_x012", 3, lambda x: ((x & 3) == 3) ^ ((x & 7) == 7)),
        ("bent_4var_x0x1_xor_x2x3", 4, lambda x: (((x & 3) == 3) ^ (((x >> 2) & 3) == 3))),
    ]
    rows = [verify_function(lbl, n, fn) for lbl, n, fn in fn_specs]

    by_lbl = {r["label"]: r for r in rows}
    assert by_lbl["const_0"]["delta_partial"] is None
    assert by_lbl["const_1"]["delta_partial"] is None
    assert by_lbl["const_1"]["maximal_supp"] == [0]  # empty subset only!
    assert by_lbl["linear_x0_xor_x2"]["delta_partial"] == 1
    assert by_lbl["and_3"]["delta_partial"] == 3
    assert by_lbl["maj_3"]["delta_partial"] == 2
    assert 7 not in by_lbl["maj_3"]["maximal_supp"]  # c_{123} = 0 on MAJ3!
    assert by_lbl["mixed_nonmax_x01_xor_x012"]["delta_partial"] == 3  # {0,1} NOT maximal because {0,1,2} in supp!
    assert by_lbl["bent_4var_x0x1_xor_x2x3"]["delta_partial"] == 2

    # Check 3: Theorem thm:conp fixed-K TAUT reduction (K=2, m=2 -> n=4, X={0,1} mask=3)
    # Tautology psi(y0, y1) = (y0 | ~y0) & (y1 | 1) == 1 identically:
    taut_res = verify_function("conp_taut_K2", 4, lambda z: 1 if ((z & 3) == 3) else 0)
    assert taut_res["delta_partial"] == 2 and taut_res["nonempty_certs"] == [3]

    # Non-tautology psi(y0, y1) = y0 | y1 (false only at y=0):
    # Wait: for f = x0*x1*(y0 | y1) = x0*x1*(y0 ^ y1 ^ y0*y1) -> supp = {{0,1,2}, {0,1,3}, {0,1,2,3}}; maximal supp = {{0,1,2,3}} (size 4 > K=2)!
    nontaut_res = verify_function("conp_nontaut_K2", 4, lambda z: 1 if ((z & 3) == 3 and ((z >> 2) & 3) != 0) else 0)
    assert nontaut_res["delta_partial"] == 4 and all(popcount(S) > 2 for S in nontaut_res["nonempty_certs"])

    # Non-tautology psi2(y0, y1) = y0 ^ y1 (balanced, false at half inputs!): supp = {{0,1,2}, {0,1,3}}, Delta=3 > K=2!
    nontaut_bal = verify_function("conp_nontaut_xor_K2", 4, lambda z: 1 if ((z & 3) == 3 and (((z >> 2) & 1) ^ ((z >> 3) & 1)) == 1) else 0)
    assert nontaut_bal["delta_partial"] == 3 and nontaut_bal["delta_partial"] > 2

    # Check 4: Theorem thm:np k=n SAT reduction f(y0,y1,z) = z * phi(y0,y1)
    sat_res = verify_function("np_sat_k3", 3, lambda w: 1 if (((w >> 2) & 1) == 1 and ((w & 3) == 2)) else 0)
    unsat_res = verify_function("np_unsat_k3", 3, lambda w: 1 if (((w >> 2) & 1) == 1 and ((w & 3) == 0 and (w & 1) == 1)) else 0)
    assert sat_res["delta_partial"] is not None and sat_res["delta_partial"] <= 3
    assert unsat_res["delta_partial"] is None

    cert = {
        "cycle": 416,
        "arxiv_id": "2611.38941",
        "title": "Boolean Derivative Certificates and Maximal ANF Terms",
        "checks": {
            "1_and_2_correspondence_and_examples": {
                "status": "PASS",
                "rows": rows,
            },
            "3_conp_fixed_k_taut_reduction": {
                "status": "PASS",
                "taut_res": taut_res,
                "nontaut_or_res": nontaut_res,
                "nontaut_xor_res": nontaut_bal,
            },
            "4_np_k_eq_n_sat_reduction": {
                "status": "PASS",
                "sat_res": sat_res,
                "unsat_res": unsat_res,
            },
        },
        "overall": "PASS",
    }

    canonical = json.dumps(cert, sort_keys=True, indent=2).encode("utf-8") + b"\n"
    out_path = Path(__file__).with_name("cert_boolean_derivative_certificates.json")
    out_path.write_bytes(canonical)
    cert_sha = hashlib.sha256(out_path.read_bytes()).hexdigest()
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()

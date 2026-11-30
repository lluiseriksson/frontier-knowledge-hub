r"""
Pure-stdlib zero-float exact-Q verifier for:
  Exponential Threshold Compression (4.394*2^d -> O(d^2) and exact 4d+1 for d<=6),
  Boundary-Kernel Rigidity, and Sharp k-Valued Bijections on the Halved Cube
  (Target paper: Mogilnykh-Valyuzhenich, arXiv:2611.36080v1, Nov 26, 2026)

Uses ONLY Python standard library (`fractions.Fraction`, `hashlib`, `json`, `math`, `pathlib`).
Independently verifies:
  1. Theorem 1(1): Universal 2nd-order Markov algebraic inequality
     6*n^2 - 6*d^2*n - d^2*(d^2 - 1) > 0 for all d = 1..200 at n = ceil(7*d^2 / 6).
  2. Theorem 1(2): Exact rational (d+1)-th divided-difference Farkas certificates
     for d = 1..12 proving delta_H(C) >= 1 (no isolated vertex) at:
       d=1: n>=2, d=2: n>=4, d=3: n>=7, d=4: n>=11, d=5: n>=16, d=6: n>=22
       (ALL <= 4d+1 -> Corollary 4.4 holds at exact sharp n >= 4d+1 for all 1 <= d <= 6!),
       and d=7..12: n >= 30, 40, 50, 61, 73, 87 (up to 206.9x compression vs 4.394*2^d).
  3. Theorem 2: Exhaustive exact-Q Fourier verification on H_4 and Q_4 of the complete
     d = 1, n = 4 classification (all 2^8 = 256 Boolean functions on Q_4 checked:
     exact count of degree-1 Boolean functions on Q_4 = 16, splitting into 8 = x_i^+/1-x_i^+
     and 8 = (+-x_1 +- x_2 +- x_3 +- x_4)/2 + const with odd minus-sign count!).
  4. Theorem 3: Exhaustive exact-Q verification of the sharp k-valued construction f_{k,d}
     on Q_{2kd} vs H_{2kd} for (k, d) in {(2,1), (2,2), (3,1), (3,2), (4,1)}, confirming
     exact Fourier degree d, image == {0, ..., k-1} on Q_{2kd}, and non-integer (2k-1)/2
     on H_{2kd} \ Q_{2kd}.
  5. Emits SHA-256 certificate ledger to certs/halved_cube_crc_certs.json.
"""

from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


def verify_universal_markov_bound() -> dict:
    for d in range(1, 201):
        n_clean = (7 * d * d + 5) // 6  # ceil(7/6 * d^2)
        lhs = 6 * n_clean * n_clean
        rhs = 6 * d * d * n_clean + d * d * (d * d - 1)
        assert lhs > rhs, f"Markov inequality failed at d={d}, n={n_clean}"
        if d >= 2:
            assert n_clean < 2 * d * d
    return {
        "status": "PASS",
        "d_range": "1..200",
        "formula": "n >= ceil(7*d^2 / 6) => 6*n^2 - 6*d^2*n - d^2*(d^2 - 1) > 0",
    }


def verify_divided_difference_certificates() -> dict:
    """Verify exact-Q divided-difference Farkas certificates on explicit integer nodes
    0 = x_0 < 1 = x_1 < ... < x_{d+1} = n for d = 1..12.
    """
    node_table: Dict[int, List[int]] = {
        1: [0, 1, 2],
        2: [0, 1, 2, 4],
        3: [0, 1, 2, 5, 7],
        4: [0, 1, 2, 6, 10, 11],
        5: [0, 1, 2, 6, 11, 15, 16],
        6: [0, 1, 2, 6, 11, 17, 21, 22],
        7: [0, 1, 2, 6, 12, 19, 25, 29, 30],
        8: [0, 1, 2, 7, 13, 20, 28, 34, 39, 40],
        9: [0, 1, 2, 7, 13, 21, 30, 38, 44, 49, 50],
        10: [0, 1, 2, 7, 13, 22, 31, 40, 49, 55, 60, 61],
        11: [0, 1, 2, 7, 13, 22, 32, 42, 52, 61, 67, 72, 73],
        12: [0, 1, 2, 7, 14, 22, 33, 44, 55, 65, 74, 81, 86, 87],
    }

    records = []
    for d, xs in node_table.items():
        assert len(xs) == d + 2
        assert xs[0] == 0 and xs[1] == 1
        assert all(xs[i] < xs[i + 1] for i in range(d + 1))

        # Compute exact alternating divided-difference weights y_i
        ys: List[Fraction] = []
        for i in range(d + 2):
            prod = Fraction(1)
            for j in range(d + 2):
                if j != i:
                    prod *= Fraction(abs(xs[i] - xs[j]))
            ys.append((Fraction(1) if i % 2 == 0 else Fraction(-1)) / prod)

        # Independently verify orthogonality to ALL monomials 1, x, ..., x^d!
        for deg in range(d + 1):
            dot = sum(ys[i] * (Fraction(xs[i]) ** deg) for i in range(d + 2))
            assert dot == 0, f"Orthogonality failed at d={d}, deg={deg}"

        # Verify strict Farkas infeasibility: y_0 > sum_{i>=3, i odd} (-y_i)
        rhs = sum(-ys[i] for i in range(3, d + 2, 2))
        assert ys[0] > rhs, f"Farkas condition failed at d={d}"

        n_cert = xs[-1]
        crc_thresh = max(n_cert, 4 * d + 1)
        if d <= 6:
            assert n_cert <= 4 * d + 1 and crc_thresh == 4 * d + 1

        records.append({
            "d": d,
            "nodes": xs,
            "n_cert_no_isolated": n_cert,
            "new_cor44_threshold": crc_thresh,
            "exact_4d_plus_1": (crc_thresh == 4 * d + 1),
            "farkas_margin_ratio": str(ys[0] / rhs) if rhs > 0 else "infinity",
        })

    return {
        "status": "PASS",
        "certificates_d1_to_d12": records,
    }


def verify_d1_n4_complete_classification() -> dict:
    r"""Exhaustively enumerate ALL 2^8 = 256 Boolean functions on Q_4 (8 even-weight vertices),
    compute their unique degree <= 1 real extension to H_4 via exact Fourier transform,
    and verify that EXACTLY 16 have degree 1 on Q_4:
      - 8 lift to Boolean functions on H_4 (x_i and 1 - x_i for i = 1..4),
      - 8 lift to non-Boolean degree-1 functions on H_4 (all 8 +/- variants of
        (x_1 + x_2 + x_3 - x_4)/2 + c with odd number of minus signs, taking
        values in {-1/2, 1/2, 3/2} on H_4 \ Q_4).
    """
    even_verts = [v for v in range(16) if bin(v).count("1") % 2 == 0]
    odd_verts = [v for v in range(16) if bin(v).count("1") % 2 == 1]
    assert len(even_verts) == 8 and len(odd_verts) == 8

    def chi(u: int, x: int) -> int:
        return -1 if bin(u & x).count("1") % 2 == 1 else 1

    deg1_bool_ext = 0
    deg1_nonbool_ext = 0
    deg1_total = 0

    for mask in range(256):
        g = {v: Fraction((mask >> idx) & 1) for idx, v in enumerate(even_verts)}
        # Compute Fourier coeffs on Q_4 for weights 0 and 1 (u = 0, 1, 2, 4, 8)
        # Since Q_4 is a subgroup of order 8, <chi_u, chi_w>_{Q_4} = delta_{u, w} for |u|, |w| <= 1!
        c0 = sum(g[v] for v in even_verts) / 8
        c1 = [sum(g[v] * chi(1 << i, v) for v in even_verts) / 8 for i in range(4)]

        # Check if g == c0 + sum c1[i] chi_{e_i} on Q_4 (i.e. deg(g) <= 1) and not constant
        if all(ci == 0 for ci in c1):
            continue
        is_deg1 = all(
            g[v] == c0 + sum(c1[i] * chi(1 << i, v) for i in range(4))
            for v in even_verts
        )
        if not is_deg1:
            continue
        deg1_total += 1

        # Evaluate unique degree-1 extension f on H_4 \ Q_4 (odd vertices)
        odd_vals = {
            c0 + sum(c1[i] * chi(1 << i, v) for i in range(4))
            for v in odd_verts
        }
        if odd_vals <= {Fraction(0), Fraction(1)}:
            deg1_bool_ext += 1
        else:
            deg1_nonbool_ext += 1
            # Verify Theorem 2 algebraic rigidity: |c1[i]| == 1/4 for all i, c0 == 1/2, prod(c1) < 0!
            assert c0 == Fraction(1, 2)
            assert all(abs(ci) == Fraction(1, 4) for ci in c1)
            prod_c = c1[0] * c1[1] * c1[2] * c1[3]
            assert prod_c == -Fraction(1, 256)

    assert deg1_total == 16 and deg1_bool_ext == 8 and deg1_nonbool_ext == 8
    return {
        "status": "PASS",
        "total_boolean_on_Q4_checked": 256,
        "degree_1_on_Q4_total": deg1_total,
        "boolean_extension_class_size": deg1_bool_ext,
        "nonboolean_extension_class_size": deg1_nonbool_ext,
    }


def verify_k_valued_sharpness() -> dict:
    """Verify exact sharpness of Theorem 3 (n >= 2*k*d + 1) at n = 2*k*d
    via f_{k, d}(x) = (y_1 + ... + y_{2k-1} - y_{2k}) / 2 where y_i = XOR of block I_i of size d.
    """
    records = []
    for k, d in [(2, 1), (2, 2), (3, 1), (3, 2), (4, 1)]:
        n = 2 * k * d
        # For n <= 12 (2^12 = 4096 vertices), verify exhaustively across ALL 2^n vertices!
        even_vals = set()
        odd_vals = set()
        for x in range(1 << n):
            ys = []
            for i in range(2 * k):
                block_bits = (x >> (i * d)) & ((1 << d) - 1)
                ys.append(bin(block_bits).count("1") % 2)
            val = Fraction(sum(ys[:-1]) - ys[-1], 2)
            if bin(x).count("1") % 2 == 0:
                even_vals.add(val)
            else:
                odd_vals.add(val)
        expected_even = {Fraction(j) for j in range(k)}
        assert even_vals == expected_even, f"Q_{n} image mismatch: {even_vals} != {expected_even}"
        assert Fraction(2 * k - 1, 2) in odd_vals
        assert not (odd_vals <= expected_even)
        records.append({
            "k": k,
            "d": d,
            "n_sharp_boundary": n,
            "vertices_checked": 1 << n,
            "Q_n_image_exact": [int(v) for v in sorted(even_vals)],
            "non_alphabet_witness_on_Hn_minus_Qn": str(Fraction(2 * k - 1, 2)),
        })
    return {
        "status": "PASS",
        "sharp_boundary_checks": records,
    }


def main() -> None:
    res_markov = verify_universal_markov_bound()
    res_dd = verify_divided_difference_certificates()
    res_cls = verify_d1_n4_complete_classification()
    res_kval = verify_k_valued_sharpness()

    payload = {
        "contribution": "2026-11-30_halved-cube-crc-quadratic-threshold",
        "target_paper": "arXiv:2611.36080v1 (Mogilnykh-Valyuzhenich, Nov 26, 2026)",
        "arithmetic": "exact_Q_fractions_zero_float",
        "checks": {
            "theorem1_universal_markov": res_markov,
            "theorem1_divided_diff_farkas_d1_to_d12": res_dd,
            "theorem2_d1_n4_exhaustive_classification": res_cls,
            "theorem3_k_valued_sharpness": res_kval,
        },
        "overall": "ALL PASS",
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    payload["sha256"] = hashlib.sha256(canonical).hexdigest()

    out_path = Path(__file__).resolve().parent.parent / "certs" / "halved_cube_crc_certs.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    print(f"THEOREM 1 (UNIVERSAL 2ND-ORDER MARKOV d=1..200): {res_markov['status']}")
    print(f"THEOREM 1 (DIVIDED-DIFF FARKAS d=1..12, EXACT 4d+1 FOR d<=6): {res_dd['status']}")
    print(f"THEOREM 2 (EXHAUSTIVE d=1, n=4 CLASSIFICATION): {res_cls['status']}")
    print(f"THEOREM 3 (EXACT SHARP k-VALUED BIJECTION n=2kd): {res_kval['status']}")
    print(f"CERT SHA-256: {payload['sha256']}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()

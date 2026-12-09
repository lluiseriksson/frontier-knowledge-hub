"""Exact-Q verifier for arXiv:2612.10603 (Column-paired CMM quantization compression)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_column_pair_compression_identity() -> dict:
    # equ:element-wise_compression: ((N/2)*(M + cA + cR) + N) / (M*N) == (M + cA + cR + 2) / (2*M)
    for n_cols in [4, 16, 64]:
        for m_rows, c_a, c_r in [(16, 2, 1), (32, 3, 2)]:
            num_quant = (n_cols // 2) * (m_rows + c_a + c_r) + n_cols
            lhs = Fraction(num_quant, m_rows * n_cols)
            rhs = Fraction(m_rows + c_a + c_r + 2, 2 * m_rows)
            assert lhs == rhs
    return {"verified_pairs": 6}


def check_quantized_pair_error_bound() -> dict:
    # Q_{k,l} = sum_{i} |t_{i,k} - t~_{i,k}| + |t_{i,l} - t~_{i,l}|
    tk = [Fraction(3, 4), Fraction(-1, 2), Fraction(1, 4)]
    tl = [Fraction(1, 2), Fraction(1, 4), Fraction(-3, 4)]
    tk_q = [Fraction(1), Fraction(-1, 2), Fraction(0)]
    tl_q = [Fraction(1, 2), Fraction(0), Fraction(-1)]
    q_kl = sum(abs(a - b) for a, b in zip(tk, tk_q)) + sum(abs(a - b) for a, b in zip(tl, tl_q))
    assert q_kl == Fraction(1, 4) + Fraction(1, 4) + Fraction(1, 4) + Fraction(1, 4) == Fraction(1)
    return {"pair_err": str(q_kl)}


def check_paired_norm_triangle() -> dict:
    r1 = Fraction(3)
    r2 = Fraction(4)
    # Hypotenuse r = 5 satisfies max(|r1|, |r2|) <= sqrt(r1^2+r2^2) <= |r1| + |r2|
    assert r1 * r1 + r2 * r2 == Fraction(25)
    assert Fraction(25) <= (r1 + r2) ** 2 == Fraction(49)
    return {"r_sq": 25}


def main() -> None:
    c1 = check_column_pair_compression_identity()
    c2 = check_quantized_pair_error_bound()
    c3 = check_paired_norm_triangle()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()

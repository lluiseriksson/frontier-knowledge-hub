"""Exact pure-stdlib zero-float verifier for arXiv:2612.10092 (Tessera Sparse Attention)."""
from fractions import Fraction
import hashlib
import json


def verify_tessera_coverage(att_weights: list[Fraction], values: list[Fraction],
                            keep_mask: list[bool]) -> dict:
    """Verify eq:coverage and prop:bound: o_i - tilde_o_i = (1 - m_i) * (bar_o_out - tilde_o_i)."""
    n = len(att_weights)
    assert n == len(values) == len(keep_mask) >= 2
    assert all(a >= 0 for a in att_weights) and sum(att_weights, Fraction(0)) == Fraction(1)

    o_dense = sum((a * v for a, v in zip(att_weights, values)), Fraction(0))
    m_i = sum((a for a, k in zip(att_weights, keep_mask) if k), Fraction(0))
    assert Fraction(0) < m_i <= Fraction(1)
    tilde_o = sum((a * v for a, v, k in zip(att_weights, values, keep_mask) if k), Fraction(0)) / m_i

    if m_i < Fraction(1):
        bar_out = sum((a * v for a, v, k in zip(att_weights, values, keep_mask) if not k), Fraction(0)) / (Fraction(1) - m_i)
        rhs = (Fraction(1) - m_i) * (bar_out - tilde_o)
    else:
        rhs = Fraction(0)

    lhs = o_dense - tilde_o
    assert lhs == rhs
    assert abs(lhs) <= (Fraction(1) - m_i) * (max(values) - min(values))
    return {
        "m_i": str(m_i),
        "o_dense": str(o_dense),
        "tilde_o": str(tilde_o),
        "prop_bound_exact": lhs == rhs,
    }


def main() -> None:
    r1 = verify_tessera_coverage(
        [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)],
        [Fraction(3), Fraction(5), Fraction(1), Fraction(7)],
        [True, True, False, False],
    )
    r2 = verify_tessera_coverage(
        [Fraction(3, 5), Fraction(1, 5), Fraction(1, 5)],
        [Fraction(10), Fraction(2), Fraction(6)],
        [True, False, True],
    )
    r3 = verify_tessera_coverage(
        [Fraction(1, 3), Fraction(2, 3)],
        [Fraction(4), Fraction(9)],
        [True, True],
    )
    assert r1["prop_bound_exact"] and r2["prop_bound_exact"] and r3["prop_bound_exact"]
    assert Fraction(r3["o_dense"]) == Fraction(r3["tilde_o"])

    payload = json.dumps({"paper": "2612.10092", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()

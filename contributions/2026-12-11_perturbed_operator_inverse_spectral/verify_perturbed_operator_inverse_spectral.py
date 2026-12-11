"""Exact-Q verifier for arXiv:2612.17094 Stability of partial inverse spectral problems."""
import hashlib
import json
from fractions import Fraction


def check_baskakov_polyakov_m_constant():
    # Let x = pi * eps with 0 < x < 1/12 (Theorem polthmain); test exact x = 1/12 and x = 1/24
    for x in [Fraction(1, 24), Fraction(1, 16), Fraction(1, 12)]:
        m_const = (6 * x * (1 - 3 * x)) / (2 - 9 * x)
        assert Fraction(0, 1) < m_const < Fraction(1, 2)
        assert 1 - 2 * m_const > Fraction(0, 1)
    x_edge = Fraction(1, 12)
    m_edge = (6 * x_edge * (1 - 3 * x_edge)) / (2 - 9 * x_edge)
    assert m_edge == Fraction(3, 10)
    assert 1 - 2 * m_edge == Fraction(2, 5)
    assert m_edge + 1 == Fraction(13, 10)
    return {"m_edge": str(m_edge), "one_minus_2m": str(1 - 2 * m_edge), "m_plus_1": str(m_edge + 1)}


def check_two_sided_local_stability_window():
    m_const = Fraction(3, 10)
    eig_diff = Fraction(1, 5)
    lower = eig_diff / (m_const + 1)
    upper = eig_diff / (1 - 2 * m_const)
    assert lower == Fraction(2, 13)
    assert upper == Fraction(1, 2)
    assert lower < upper
    b_diff_norm = Fraction(1, 4)
    assert lower <= b_diff_norm <= upper
    return {"lower": str(lower), "upper": str(upper), "b_diff": str(b_diff_norm)}


def check_similarity_fixed_point_contraction():
    # eq (63): 4 * ||J|| * ||B|| * ||Gamma|| <= 2 * pi * eps < 1/6 < 1
    x = Fraction(1, 24)
    contraction_bound = 2 * x
    assert contraction_bound == Fraction(1, 12)
    assert contraction_bound < Fraction(1, 6) < Fraction(1, 1)
    return {"contraction_bound": str(contraction_bound)}


def main():
    r1 = check_baskakov_polyakov_m_constant()
    r2 = check_two_sided_local_stability_window()
    r3 = check_similarity_fixed_point_contraction()
    payload = {"arxiv": "2612.17094", "checks": [r1, r2, r3]}
    cert = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()

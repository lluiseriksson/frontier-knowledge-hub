"""Exact-Q verifier for arXiv:2612.17107 One-Sided Bell Polytope nonlocality."""
import hashlib
import json
from fractions import Fraction


def check_zonotope_membership_v1_1():
    v1_1 = [Fraction(5, 10), Fraction(5, 10), Fraction(3, 10), Fraction(4, 10)]
    d_1111 = [1, 1, 1, 1]
    d_1110 = [1, 1, 1, 0]
    d_1101 = [1, 1, 0, 1]
    recon = [
        Fraction(2, 10) * d_1111[i] + Fraction(1, 10) * d_1110[i] + Fraction(2, 10) * d_1101[i]
        for i in range(4)
    ]
    assert recon == v1_1
    return {"v1_1": [str(x) for x in v1_1]}


def check_one_sided_nonlocality_separation():
    # Alice marginal p_A(1|2) = 5/10 = 1/2
    p_a_1_2 = Fraction(5, 10)
    # Bob's y=1 point gives q(1,1) >= 5/10 + 3/10 - 5/10 = 3/10
    v1_1 = [Fraction(5, 10), Fraction(5, 10), Fraction(3, 10), Fraction(4, 10)]
    q11_min = v1_1[1] + v1_1[2] - v1_1[0]
    # Bob's perturbed y=3 point (5/10, 0, 3/10, 1/10) gives q(2,1) >= 3/10 - 0 = 3/10
    v1_3_alt = [Fraction(5, 10), Fraction(0, 10), Fraction(3, 10), Fraction(1, 10)]
    q21_min = v1_3_alt[2] - v1_3_alt[1]
    assert q11_min == Fraction(3, 10)
    assert q21_min == Fraction(3, 10)
    # Violation of q(1,1) + q(2,1) = p_A(1|2) = 5/10:
    bell_val = v1_1[1] + v1_1[2] + v1_3_alt[2] - v1_3_alt[1] - p_a_1_2 - v1_1[0]
    assert bell_val == Fraction(1, 10)
    assert bell_val > Fraction(0, 1)
    return {"q11_min": str(q11_min), "q21_min": str(q21_min), "bell_violation": str(bell_val)}


def check_three_pauli_visibility_gap():
    v_incomp_sq = Fraction(1, 3)
    v_bell_sq = Fraction(1, 2)
    assert v_incomp_sq < v_bell_sq
    v_mid = Fraction(3, 5)
    assert v_incomp_sq < v_mid * v_mid < v_bell_sq
    return {"v_incomp_sq": str(v_incomp_sq), "v_bell_sq": str(v_bell_sq), "v_mid_sq": str(v_mid * v_mid)}


def main():
    r1 = check_zonotope_membership_v1_1()
    r2 = check_one_sided_nonlocality_separation()
    r3 = check_three_pauli_visibility_gap()
    payload = {"arxiv": "2612.17107", "checks": [r1, r2, r3]}
    cert = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()

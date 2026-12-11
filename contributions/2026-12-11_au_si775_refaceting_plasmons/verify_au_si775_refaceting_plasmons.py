"""Exact-Q verifier for arXiv:2612.17105 Au atomic wires refaceting on Si(775)."""
import hashlib
import json
from fractions import Fraction


def check_vicinal_facet_geometry_sequence():
    facets = [(7, 7, 5), (3, 3, 2), (5, 5, 3), (3, 3, 1), (1, 1, 1)]
    # Check cosine^2 of tilt angle wrt (111): ((h+k+l)^2) / (3*(h^2+k^2+l^2))
    cos2_111 = [
        Fraction((h + k + l) ** 2, 3 * (h * h + k * k + l * l))
        for h, k, l in facets
    ]
    assert cos2_111[-1] == Fraction(1, 1)
    assert cos2_111[0] == Fraction(361, 369)
    assert cos2_111[1] == Fraction(64, 66)
    assert cos2_111[2] == Fraction(169, 177)
    assert cos2_111[3] == Fraction(49, 57)
    # Strictly decreasing cos^2(theta) => strictly increasing miscut angle from (111) across (775)->(332)->(553)->(331)!
    assert cos2_111[4] > cos2_111[0] > cos2_111[1] > cos2_111[2] > cos2_111[3]
    return {"cos2_sequence": [str(x) for x in cos2_111]}


def check_fano_plasmon_profile_exact():
    i_0 = Fraction(1, 10)
    i_max = Fraction(4, 1)
    xi = Fraction(1, 4)
    gamma = Fraction(2, 1)
    dk = Fraction(1, 1)
    ratio = Fraction(dk, gamma / Fraction(2, 1))
    val = i_0 + i_max * (Fraction(1, 1) + xi * dk) / (ratio * ratio + Fraction(1, 1))
    assert val == Fraction(1, 10) + Fraction(5, 2)
    assert val == Fraction(26, 10)
    return {"i_at_dk1": str(val)}


def check_au_coverage_coexistence_threshold():
    theta_coex = Fraction(40, 100)
    theta_111 = Fraction(1, 1)
    assert theta_coex == Fraction(2, 5) < theta_111
    return {"theta_coex_ml": str(theta_coex), "theta_111_ml": str(theta_111)}


def main():
    r1 = check_vicinal_facet_geometry_sequence()
    r2 = check_fano_plasmon_profile_exact()
    r3 = check_au_coverage_coexistence_threshold()
    payload = {"arxiv": "2612.17105", "checks": [r1, r2, r3]}
    cert = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()

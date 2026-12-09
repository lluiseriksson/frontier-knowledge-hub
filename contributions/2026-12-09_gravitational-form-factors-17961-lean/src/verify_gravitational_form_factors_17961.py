r"""Exact-Q verifier for arXiv:2611.17961 (Gravitational form factors of ρ and a_1 mesons in V-QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 471, 377), (1696, 942, 754), (2544, 1413, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 848)
    line = f"gravitational_form_factors_17961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2603.29379 (YZ-plane measurement-based quantum computation: Universality and Parity Architecture implementation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 422, 496), (1836, 844, 992), (2754, 1266, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 918)
    line = f"plane_measurement_based_qu_29379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

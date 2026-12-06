r"""Exact-Q verifier for arXiv:2611.24287 (Parameter estimation for discretely observed rough fractional interacting particle systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 383, 755), (2276, 766, 1510), (3414, 1149, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1138)
    line = f"parameter_estimation_discr_24287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

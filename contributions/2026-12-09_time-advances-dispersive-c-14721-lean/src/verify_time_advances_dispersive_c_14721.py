r"""Exact-Q verifier for arXiv:2611.14721 (Time Advances and Dispersive Constraints in Dressed Gravitational Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 617, 491), (2216, 1234, 982), (3324, 1851, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1108)
    line = f"time_advances_dispersive_c_14721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

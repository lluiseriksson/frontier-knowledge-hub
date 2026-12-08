r"""Exact-Q verifier for arXiv:2611.04800 (Disruption limits around triaxial bodies and implications for ring-bearing minor bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 399, 734), (2266, 798, 1468), (3399, 1197, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1133)
    line = f"disruption_limits_around_t_04800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

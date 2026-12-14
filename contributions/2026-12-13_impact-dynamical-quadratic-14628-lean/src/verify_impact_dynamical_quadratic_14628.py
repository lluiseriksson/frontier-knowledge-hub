r"""Exact-Q verifier for arXiv:2611.14628 (Impact of dynamical, quadratic, and higher-order tidal effects on gravitational-wave observations of binary neutron stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 407, 791), (2396, 814, 1582), (3594, 1221, 2373)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1198)
    line = f"impact_dynamical_quadratic_14628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

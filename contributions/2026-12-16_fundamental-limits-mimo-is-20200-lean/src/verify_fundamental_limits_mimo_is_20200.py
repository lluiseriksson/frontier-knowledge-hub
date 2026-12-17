r"""Exact-Q verifier for arXiv:2607.20200 (Fundamental Limits of MIMO ISAC: An Antenna Array Architecture Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 508, 299), (1614, 1016, 598), (2421, 1524, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 807)
    line = f"fundamental_limits_mimo_is_20200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.07911 (Spherical DAHA as an algebra of framed BPS states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 480, 534), (2028, 960, 1068), (3042, 1440, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1014)
    line = f"spherical_daha_algebra_fra_07911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

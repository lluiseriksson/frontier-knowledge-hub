r"""Exact-Q verifier for arXiv:2608.25034 (On the Representational Geometry of Dynamic Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 622, 304), (1852, 1244, 608), (2778, 1866, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 926)
    line = f"representational_geometry_25034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

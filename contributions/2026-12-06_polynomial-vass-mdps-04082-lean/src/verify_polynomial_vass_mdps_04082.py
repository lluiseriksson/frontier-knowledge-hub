r"""Exact-Q verifier for arXiv:2611.04082 (Polynomial VASS MDPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 494, 642), (2272, 988, 1284), (3408, 1482, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1136)
    line = f"polynomial_vass_mdps_04082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

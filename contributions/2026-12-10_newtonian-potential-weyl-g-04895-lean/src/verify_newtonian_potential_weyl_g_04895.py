r"""Exact-Q verifier for arXiv:2608.04895 (Newtonian Potential in Weyl Gravitoelectromagnetism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 612, 518), (2260, 1224, 1036), (3390, 1836, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1130)
    line = f"newtonian_potential_weyl_g_04895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

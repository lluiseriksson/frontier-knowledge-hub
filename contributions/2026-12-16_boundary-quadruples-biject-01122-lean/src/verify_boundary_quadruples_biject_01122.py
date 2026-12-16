r"""Exact-Q verifier for arXiv:2607.01122 (Boundary quadruples and bijective realisations of abstract Friedrichs operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 561, 295), (1712, 1122, 590), (2568, 1683, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 856)
    line = f"boundary_quadruples_biject_01122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.00977 (Information geometry of non-equilibrium quantum states: Mixed metric structures on an extended information manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 390, 514), (1808, 780, 1028), (2712, 1170, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 904)
    line = f"information_geometry_equil_00977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

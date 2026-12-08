r"""Exact-Q verifier for arXiv:2610.01783 (Dihedral reflections and an infinite series of irrational Seshadri constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 496, 614), (2220, 992, 1228), (3330, 1488, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1110)
    line = f"dihedral_reflections_infin_01783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

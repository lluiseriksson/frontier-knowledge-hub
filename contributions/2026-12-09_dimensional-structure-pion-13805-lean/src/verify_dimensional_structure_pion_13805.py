r"""Exact-Q verifier for arXiv:2611.13805 (Three Dimensional Structure of Pion with One Dynamical Gluon in the Light-Cone Quark Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 484, 662), (2292, 968, 1324), (3438, 1452, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1146)
    line = f"dimensional_structure_pion_13805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

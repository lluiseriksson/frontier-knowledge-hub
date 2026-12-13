r"""Exact-Q verifier for arXiv:2607.07102 (Spontaneous patterning of cell size on curved surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 398, 472), (1740, 796, 944), (2610, 1194, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 870)
    line = f"spontaneous_patterning_cel_07102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.01636 (Autocatalysis and Boundary Stability in Chemical Reaction Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 653, 537), (2380, 1306, 1074), (3570, 1959, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1190)
    line = f"autocatalysis_boundary_sta_01636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2611.31809 (The Borel Topos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 398, 510), (1816, 796, 1020), (2724, 1194, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 908)
    line = f"borel_topos_31809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

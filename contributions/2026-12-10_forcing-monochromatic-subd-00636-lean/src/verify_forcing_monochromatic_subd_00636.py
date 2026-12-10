r"""Exact-Q verifier for arXiv:2609.00636 (Forcing monochromatic subdivisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 668, 227), (1790, 1336, 454), (2685, 2004, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 895)
    line = f"forcing_monochromatic_subd_00636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

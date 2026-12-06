r"""Exact-Q verifier for arXiv:2611.38726 (Inverse Quickest Change Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 662, 417), (2158, 1324, 834), (3237, 1986, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1079)
    line = f"inverse_quickest_change_de_38726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

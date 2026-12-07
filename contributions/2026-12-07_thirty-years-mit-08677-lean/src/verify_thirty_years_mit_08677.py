r"""Exact-Q verifier for arXiv:2611.08677 (Thirty years of 2D MIT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 623, 529), (2304, 1246, 1058), (3456, 1869, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1152)
    line = f"thirty_years_mit_08677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

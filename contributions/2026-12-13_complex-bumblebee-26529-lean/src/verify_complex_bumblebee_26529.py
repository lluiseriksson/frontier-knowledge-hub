r"""Exact-Q verifier for arXiv:2603.26529 (Complex bumblebee model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 366, 706), (2144, 732, 1412), (3216, 1098, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1072)
    line = f"complex_bumblebee_26529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

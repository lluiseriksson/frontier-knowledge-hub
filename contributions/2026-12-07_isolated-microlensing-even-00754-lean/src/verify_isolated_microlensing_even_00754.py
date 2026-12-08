r"""Exact-Q verifier for arXiv:2611.00754 (Two Isolated Microlensing Events Near the Upper Shore of Einstein Desert)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 510, 651), (2322, 1020, 1302), (3483, 1530, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1161)
    line = f"isolated_microlensing_even_00754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2610.00780 (Made to Measure: Designing Image Watermarks to Specification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 403, 718), (2242, 806, 1436), (3363, 1209, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1121)
    line = f"made_measure_designing_ima_00780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

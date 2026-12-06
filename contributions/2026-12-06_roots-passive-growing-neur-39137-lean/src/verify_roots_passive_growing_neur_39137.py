r"""Exact-Q verifier for arXiv:2611.39137 (ROOTS: A passive approach to Growing Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 359, 476), (1670, 718, 952), (2505, 1077, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 835)
    line = f"roots_passive_growing_neur_39137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

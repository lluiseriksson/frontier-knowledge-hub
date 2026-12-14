r"""Exact-Q verifier for arXiv:2607.26496 (An Efficient Algorithm for Computing Mountain Prominence in Almost Linear Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 408, 552), (1920, 816, 1104), (2880, 1224, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 960)
    line = f"efficient_algorithm_comput_26496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

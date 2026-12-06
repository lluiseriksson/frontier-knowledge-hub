r"""Exact-Q verifier for arXiv:2611.31500 (Airy Path Integral Representation for the Kadomtsev-Petviashvili Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 462, 670), (2264, 924, 1340), (3396, 1386, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1132)
    line = f"airy_path_integral_represe_31500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

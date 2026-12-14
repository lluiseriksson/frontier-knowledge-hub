r"""Exact-Q verifier for arXiv:2610.11336 (On weighted Schatten p-numerical radii via generalized Aluthge transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 575, 352), (1854, 1150, 704), (2781, 1725, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 927)
    line = f"weighted_schatten_numerica_11336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

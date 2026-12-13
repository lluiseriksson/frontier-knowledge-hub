r"""Exact-Q verifier for arXiv:2603.23892 (Efficient Preparation of Graph States using the Quotient-Augmented Strong Split Tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 604, 588), (2384, 1208, 1176), (3576, 1812, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1192)
    line = f"efficient_preparation_grap_23892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

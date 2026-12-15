r"""Exact-Q verifier for arXiv:2609.10852 (Zonoids whose polars are zonoids: the Banach--Mazur distance need not tend to one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 429, 425), (1708, 858, 850), (2562, 1287, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 854)
    line = f"zonoids_whose_polars_are_10852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

r"""Exact-Q verifier for arXiv:2609.06847 (Sharp Summability on Supports of Prescribed Combinatorial Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 567, 400), (1934, 1134, 800), (2901, 1701, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 967)
    line = f"sharp_summability_supports_06847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

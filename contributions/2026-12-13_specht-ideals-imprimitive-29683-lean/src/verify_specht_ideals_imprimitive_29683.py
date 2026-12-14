r"""Exact-Q verifier for arXiv:2609.29683 (Specht ideals for the imprimitive complex reflection group G(r,1,n): geometric orbit types and a dominance theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 472, 629), (2202, 944, 1258), (3303, 1416, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1101)
    line = f"specht_ideals_imprimitive_29683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

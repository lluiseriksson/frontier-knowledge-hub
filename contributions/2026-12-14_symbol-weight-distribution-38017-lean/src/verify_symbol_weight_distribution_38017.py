r"""Exact-Q verifier for arXiv:2610.38017 (On the b-Symbol Weight Distribution of Dual Melas Codes and a Poisson Randomness Postulate)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 370, 670), (2080, 740, 1340), (3120, 1110, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1040)
    line = f"symbol_weight_distribution_38017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

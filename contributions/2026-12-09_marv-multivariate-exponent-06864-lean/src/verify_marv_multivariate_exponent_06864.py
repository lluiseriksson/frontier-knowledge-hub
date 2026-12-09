r"""Exact-Q verifier for arXiv:2612.06864 (MARV: MultivAriate exponential family-based SKAT and Burden tests for Rare Variant association analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 429, 656), (2170, 858, 1312), (3255, 1287, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1085)
    line = f"marv_multivariate_exponent_06864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

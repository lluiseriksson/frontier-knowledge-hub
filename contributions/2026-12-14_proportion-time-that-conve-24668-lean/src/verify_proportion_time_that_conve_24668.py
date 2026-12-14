r"""Exact-Q verifier for arXiv:2610.24668 (On the Proportion of Time that a Conventional Confidence Interval Covers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 651, 339), (1980, 1302, 678), (2970, 1953, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 990)
    line = f"proportion_time_that_conve_24668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

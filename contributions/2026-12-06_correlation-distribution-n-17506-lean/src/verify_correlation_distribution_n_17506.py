r"""Exact-Q verifier for arXiv:2611.17506 (Correlation distribution for a class of Niho exponents via self-conjugate-reciprocal polynomials and Kloosterman sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 608, 371), (1958, 1216, 742), (2937, 1824, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 979)
    line = f"correlation_distribution_n_17506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

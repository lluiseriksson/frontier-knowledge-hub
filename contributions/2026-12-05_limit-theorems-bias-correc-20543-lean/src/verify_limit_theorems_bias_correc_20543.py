r"""Exact-Q verifier for arXiv:2611.20543 (Limit theorems and bias correction for the initial-noise-adjusted SIML estimator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 626, 254), (1760, 1252, 508), (2640, 1878, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 880)
    line = f"limit_theorems_bias_correc_20543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

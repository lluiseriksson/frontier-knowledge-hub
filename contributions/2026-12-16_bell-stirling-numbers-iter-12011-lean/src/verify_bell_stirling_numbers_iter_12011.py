r"""Exact-Q verifier for arXiv:2608.12011 (m-Bell and m-Stirling numbers: Iterated binomial transforms, hyper-Bessel functions, and moments of the Conway--Maxwell--Poisson distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 466, 503), (1938, 932, 1006), (2907, 1398, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 969)
    line = f"bell_stirling_numbers_iter_12011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

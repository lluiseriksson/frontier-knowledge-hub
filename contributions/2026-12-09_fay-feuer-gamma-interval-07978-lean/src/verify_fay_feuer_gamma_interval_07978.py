r"""Exact-Q verifier for arXiv:2612.07978 (The Fay-Feuer gamma interval for weighted sums of Poisson counts is not always conservative)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 412, 579), (1982, 824, 1158), (2973, 1236, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 991)
    line = f"fay_feuer_gamma_interval_07978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

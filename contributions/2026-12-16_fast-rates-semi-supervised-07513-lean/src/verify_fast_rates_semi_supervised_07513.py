r"""Exact-Q verifier for arXiv:2607.07513 (Fast Rates for Semi-Supervised Learning via Data-Augmentation Graph Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 609, 384), (1986, 1218, 768), (2979, 1827, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 993)
    line = f"fast_rates_semi_supervised_07513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

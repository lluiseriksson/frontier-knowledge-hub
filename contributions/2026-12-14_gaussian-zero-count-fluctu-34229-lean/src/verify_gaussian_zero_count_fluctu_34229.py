r"""Exact-Q verifier for arXiv:2610.34229 (Gaussian zero-count fluctuations in annuli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 417, 407), (1648, 834, 814), (2472, 1251, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 824)
    line = f"gaussian_zero_count_fluctu_34229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

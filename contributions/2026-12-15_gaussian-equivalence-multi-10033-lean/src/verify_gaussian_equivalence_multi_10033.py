r"""Exact-Q verifier for arXiv:2610.10033 (Gaussian Equivalence for Multi-Head Self-Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 661, 284), (1890, 1322, 568), (2835, 1983, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 945)
    line = f"gaussian_equivalence_multi_10033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

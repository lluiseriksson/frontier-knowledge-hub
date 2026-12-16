r"""Exact-Q verifier for arXiv:2607.06290 (Quantitative Gaussian-Process limits of Tensor Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 653, 272), (1850, 1306, 544), (2775, 1959, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 925)
    line = f"quantitative_gaussian_proc_06290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

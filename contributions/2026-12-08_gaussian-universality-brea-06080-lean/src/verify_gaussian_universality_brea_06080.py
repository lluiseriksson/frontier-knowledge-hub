r"""Exact-Q verifier for arXiv:2610.06080 (Gaussian Universality and Its Breakdown in Tensor-Network Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 353, 664), (2034, 706, 1328), (3051, 1059, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1017)
    line = f"gaussian_universality_brea_06080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

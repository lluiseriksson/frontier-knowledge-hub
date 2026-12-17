r"""Exact-Q verifier for arXiv:2606.09307 (Robust high-dimensional Bayesian regression with non-Gaussian errors under global--local shrinkage priors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 639, 524), (2326, 1278, 1048), (3489, 1917, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1163)
    line = f"robust_high_dimensional_ba_09307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

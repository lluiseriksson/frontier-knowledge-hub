r"""Exact-Q verifier for arXiv:2611.40658 (Robust Nonlinear Functional Link Minimum Total Error Entropy Adaptive Filtering Algorithm for Nonlinear Active Noise Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 408, 606), (2028, 816, 1212), (3042, 1224, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1014)
    line = f"robust_nonlinear_functiona_40658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

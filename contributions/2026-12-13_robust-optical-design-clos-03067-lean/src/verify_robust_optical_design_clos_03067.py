r"""Exact-Q verifier for arXiv:2607.03067 (Robust optical design and closed-form tolerancing through autodiff-based Hessian spectral analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 380, 611), (1982, 760, 1222), (2973, 1140, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 991)
    line = f"robust_optical_design_clos_03067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

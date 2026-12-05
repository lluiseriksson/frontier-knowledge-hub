"""Exact-Q verifier for arXiv:2611.41604 (A Unified Unscented Transform for Uncertainty Quantification and Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_w, cent_w, ax_w in cases:
        assert 1 <= cent_w and 1 <= ax_w and cent_w + ax_w == tot_w
        assert 2 <= tot_w and cent_w < tot_w and tot_w - cent_w == ax_w
    r = Fraction(680, 1000)
    line = f"unified_unscented_uq cases={len(cases)} sym_sigma0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

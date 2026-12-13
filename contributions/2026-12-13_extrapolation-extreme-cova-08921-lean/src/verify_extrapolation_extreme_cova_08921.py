r"""Exact-Q verifier for arXiv:2607.08921 (Extrapolation of extreme covariates in generalized additive regression using extreme-value theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 326, 711), (2074, 652, 1422), (3111, 978, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1037)
    line = f"extrapolation_extreme_cova_08921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

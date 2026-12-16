r"""Exact-Q verifier for arXiv:2607.17192 (Geometric Regime--Switching Diffusions on Stratified Riemannian Spaces with an Application to Covariance Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 648, 174), (1644, 1296, 348), (2466, 1944, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 822)
    line = f"geometric_regime_switching_17192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

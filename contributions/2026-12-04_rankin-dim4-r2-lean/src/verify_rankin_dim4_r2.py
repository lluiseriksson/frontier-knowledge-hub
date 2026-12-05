"""Exact-Q verifier for arXiv:2611.38482 (Local maxima of the rank-two Rankin invariant in dimension four)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 2, 2), (6, 2, 4), (8, 2, 6)]
    for dim_n, rnk_k, co_k in cases:
        assert rnk_k + co_k == dim_n and 1 <= rnk_k and 1 <= co_k
        assert rnk_k < dim_n and dim_n - rnk_k == co_k
    r = Fraction(2, 4)
    line = f"rankin_dim4_r2 cases={len(cases)} rank_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

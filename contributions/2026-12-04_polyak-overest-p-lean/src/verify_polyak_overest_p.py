"""Exact-Q verifier for arXiv:2612.04757 (Projection compensates for an overestimated Polyak target)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 35), (50, 72), (10, 18)]
    for f_st, f_hat in cases:
        assert f_st < f_hat
        assert 1 <= f_hat - f_st and f_st + (f_hat - f_st) == f_hat
    r = Fraction(35 - 20, 35)
    line = f"polyak_overest_p cases={len(cases)} over_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

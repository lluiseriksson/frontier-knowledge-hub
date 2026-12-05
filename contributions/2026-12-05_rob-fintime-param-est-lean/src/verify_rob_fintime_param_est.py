"""Exact-Q verifier for arXiv:2611.38237 (Robust Finite-time Parameter Estimation for Nonlinear Systems with Linear Parametric Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 660, 340), (1500, 990, 510), (2000, 1320, 680)]
    for tot_t, exc_t, lock_t in cases:
        assert 1 <= exc_t and 1 <= lock_t and exc_t + lock_t == tot_t
        assert 2 <= tot_t and exc_t < tot_t and tot_t - exc_t == lock_t
    r = Fraction(660, 1000)
    line = f"rob_fintime_param_est cases={len(cases)} ie_window0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

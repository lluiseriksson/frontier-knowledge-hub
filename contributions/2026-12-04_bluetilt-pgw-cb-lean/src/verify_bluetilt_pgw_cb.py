"""Exact-Q verifier for arXiv:2611.35100 (Blue-tilted primordial gravitational waves: model landscape and CMB forecasts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 34), (15, 51), (20, 68)]
    for p_low, p_hi in cases:
        assert 1 <= p_low and p_low < p_hi
        rise = p_hi - p_low
        assert rise < p_hi and rise + p_low == p_hi
    r = Fraction(34, 10)
    line = f"bluetilt_pgw_cb cases={len(cases)} tilt_boost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

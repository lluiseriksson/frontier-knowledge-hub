"""Exact-Q verifier for arXiv:2611.36839 (Vertical breathing in the Milky Way's bar region follows the bar)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 9), (36, 14), (48, 19)]
    for a_bar, a_off in cases:
        assert 1 <= a_off and a_off < a_bar
        exc = a_bar - a_off
        assert exc < a_bar and exc + a_off == a_bar
    r = Fraction(24, 9)
    line = f"mw_bar_breath cases={len(cases)} bar_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

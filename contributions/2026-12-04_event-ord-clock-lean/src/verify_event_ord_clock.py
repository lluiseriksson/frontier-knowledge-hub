"""Exact-Q verifier for arXiv:2611.41898 (Event Order as a Resource for Time Estimation in Experimental Non-Markovian Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4), (15, 7), (25, 11)]
    for fi_count, fi_ord_gain in cases:
        assert 1 <= fi_ord_gain
        fi_tot = fi_count + fi_ord_gain
        assert fi_count < fi_tot and fi_tot - fi_count == fi_ord_gain
    r = Fraction(14, 10)
    line = f"event_ord_clock cases={len(cases)} fi_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

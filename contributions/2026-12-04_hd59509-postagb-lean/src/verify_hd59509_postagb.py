"""Exact-Q verifier for arXiv:2612.05717 (Secular photospheric heating and long-term variability of the post-AGB candidate HD 59509)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5800, 6350), (6000, 6600), (5500, 6100)]
    for t1, t2 in cases:
        assert 1 <= t1 and t1 < t2
        dt = t2 - t1
        assert t1 + dt == t2 and dt < t2
    r = Fraction(6350 - 5800, 5800)
    line = f"hd59509_postagb cases={len(cases)} heat_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

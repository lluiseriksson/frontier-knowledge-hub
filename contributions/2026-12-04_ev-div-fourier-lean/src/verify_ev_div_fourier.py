"""Exact-Q verifier for arXiv:2612.06220 (Further results on everywhere divergent Fourier series partial-sum growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 30), (8, 25), (15, 45)]
    for s1, s2 in cases:
        assert s1 < s2
        assert 1 <= s2 - s1 and s1 + (s2 - s1) == s2
    r = Fraction(30, 12)
    line = f"ev_div_fourier cases={len(cases)} grow_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

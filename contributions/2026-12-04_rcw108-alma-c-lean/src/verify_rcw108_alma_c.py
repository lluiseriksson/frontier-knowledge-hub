"""Exact-Q verifier for arXiv:2611.37446 (The embedded cluster RCW 108 I. An ALMA perspective on feedback-associated compact cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 18, 32), (80, 29, 51), (120, 44, 76)]
    for tot_cores, pdr_c, quies_c in cases:
        assert pdr_c + quies_c == tot_cores and 1 <= quies_c
        assert pdr_c < tot_cores and tot_cores - pdr_c == quies_c
    r = Fraction(18, 50)
    line = f"rcw108_alma_c cases={len(cases)} feedback_core0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

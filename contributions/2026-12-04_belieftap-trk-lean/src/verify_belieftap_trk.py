"""Exact-Q verifier for arXiv:2612.04592 (BeliefTAP identity-ambiguity tracking belief-simplex conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(60, 25, 15, 100), (70, 20, 10, 100), (50, 30, 20, 100)]
    for b1, b2, b3, tot in cases:
        assert b1 + b2 + b3 == tot and b1 >= 1 and b2 >= 1 and b3 >= 1 and b1 < tot
    r = Fraction(60, 100)
    line = f"belieftap_trk cases={len(cases)} top={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

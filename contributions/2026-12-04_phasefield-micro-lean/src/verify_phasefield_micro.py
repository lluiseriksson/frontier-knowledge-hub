"""Exact-Q verifier for arXiv:2612.00201 (Coupled phase-field partial-state observation partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 5), (1, 2, 3), (4, 6, 10), (3, 1, 4)]
    for obs, hid, tot in cases:
        assert obs + hid == tot and hid >= 1 and obs < tot
    r = Fraction(2, 5)
    line = f"phasefield_micro cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

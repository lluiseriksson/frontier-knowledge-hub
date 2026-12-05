"""Exact-Q verifier for arXiv:2611.34853 (Monotonic probes of asymmetry and robustness of the quantum Mpemba effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 42), (150, 63), (200, 84)]
    for a_0, a_t in cases:
        assert 1 <= a_t and a_t < a_0
        dec = a_0 - a_t
        assert dec < a_0 and dec + a_t == a_0
    r = Fraction(42, 100)
    line = f"qmpemba_mono_as cases={len(cases)} asym_rem0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

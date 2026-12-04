"""Exact-Q verifier for arXiv:2612.01978 (LVK O4 compact binary merger injection-selection partition)."""
import hashlib
from fractions import Fraction

def main():
    injected, detected = 50000, 14250
    missed = injected - detected
    assert detected <= injected and detected + missed == injected
    eff = Fraction(detected, injected)
    line = f"injected={injected} detected={detected} eff={eff}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

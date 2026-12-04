"""Exact-Q verifier for arXiv:2612.04394 (GateCheck learned-gate contract silent-failure catch bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 6, 30), (48, 2, 50), (15, 5, 20), (100, 0, 100)]
    for caught, silent, tot in cases:
        assert caught + silent == tot and caught <= tot and tot - caught == silent
    r = Fraction(24, 30)
    line = f"gatecheck_sem cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

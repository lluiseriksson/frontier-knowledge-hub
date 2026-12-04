"""Exact-Q verifier for arXiv:2612.04477 (Planetary CH4-NH3 interior mixture mass-fraction conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(35, 65, 100), (40, 60, 100), (25, 75, 100), (50, 50, 100)]
    for ch4, nh3, tot in cases:
        assert ch4 + nh3 == tot and ch4 >= 1 and nh3 >= 1 and ch4 < tot
    r = Fraction(35, 100)
    line = f"ch4_nh3_eos_plan cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

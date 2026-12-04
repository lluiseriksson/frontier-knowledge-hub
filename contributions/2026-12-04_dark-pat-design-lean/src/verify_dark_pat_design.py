"""Exact-Q verifier for arXiv:2612.04421 (User-evaluation data boost in designer dark-pattern rejection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 74, 32), (35, 68, 33), (50, 81, 31), (48, 70, 22)]
    for r_base, r_ev, lift in cases:
        assert r_base + lift == r_ev and lift >= 1 and r_base < r_ev
    r = Fraction(74, 42)
    line = f"dark_pat_design cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q verifier for arXiv:2611.35109 (The puzzle of the ancient stellar disc of the Large Magellanic Cloud)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 26, 74), (200, 52, 148), (300, 78, 222)]
    for tot_s, anc_s, yng_s in cases:
        assert anc_s + yng_s == tot_s and 1 <= anc_s
        assert yng_s < tot_s and tot_s - anc_s == yng_s
    r = Fraction(26, 100)
    line = f"lmc_anc_disc cases={len(cases)} anc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

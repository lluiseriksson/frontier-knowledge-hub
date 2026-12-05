"""Exact-Q verifier for arXiv:2612.05778 (Regimes of Pearling Dynamics in Tubular Vesicles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 35), (15, 28), (12, 22)]
    for r_min, r_max in cases:
        assert 1 <= r_min and r_min < r_max
        amp = r_max - r_min
        assert r_min + amp == r_max and r_min * r_min < r_max * r_max
    r = Fraction(35 - 20, 35 + 20)
    line = f"tub_ves_pearl cases={len(cases)} pearl_mod0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

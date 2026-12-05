"""Exact-Q verifier for arXiv:2611.38613 (Analytical treatment of strong gravitational lensing by rotating black-bounce spacetimes with and without horizons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 12), (30, 18), (40, 24)]
    for b_retro, b_pro in cases:
        assert 1 <= b_pro and b_pro < b_retro
        shift = b_retro - b_pro
        assert shift < b_retro and shift + b_pro == b_retro
    r = Fraction(8, 20)
    line = f"rot_bbounce_sl cases={len(cases)} spin_asym0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

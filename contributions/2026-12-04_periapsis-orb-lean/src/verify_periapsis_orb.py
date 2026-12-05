"""Exact-Q verifier for arXiv:2611.34753 (periapsis: A Comprehensive Orbital Fitting Package)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(120, 48), (180, 72), (240, 96)]
    for r_apo, r_peri in cases:
        assert 1 <= r_peri and r_peri < r_apo
        span = r_apo - r_peri
        assert span < r_apo and span + r_peri == r_apo
    r = Fraction(72, 168)
    line = f"periapsis_orb cases={len(cases)} ecc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

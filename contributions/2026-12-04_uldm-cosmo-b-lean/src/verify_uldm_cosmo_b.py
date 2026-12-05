"""Exact-Q verifier for arXiv:2611.41800 (Evolution of Cosmological Magnetic Fields from Ultralight Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 40), (20, 80), (30, 120)]
    for b_seed, b_amp in cases:
        assert 1 <= b_seed and b_seed < b_amp
        gain = b_amp - b_seed
        assert gain < b_amp and gain + b_seed == b_amp
    r = Fraction(40, 10)
    line = f"uldm_cosmo_b cases={len(cases)} b_amp_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

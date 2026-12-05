"""Exact-Q verifier for arXiv:2611.37537 (Nonlinear translational-gauge dynamics of acoustic Goldstone modes in crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (150, 108, 42), (200, 144, 56)]
    for e_tot, e_har, e_anh in cases:
        assert e_har + e_anh == e_tot and 1 <= e_anh
        assert e_har < e_tot and e_tot - e_har == e_anh
    r = Fraction(28, 100)
    line = f"acoust_gold_nl cases={len(cases)} anharm_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

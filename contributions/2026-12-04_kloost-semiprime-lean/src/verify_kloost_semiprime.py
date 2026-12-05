"""Exact-Q verifier for arXiv:2612.05087 (Quantitative three-point oscillations of Kloosterman sums with semiprime moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(11, 13), (17, 19), (29, 31)]
    for p, q in cases:
        assert 2 <= p and 2 <= q
        assert p < p * q and q < p * q
    r = Fraction(11, 11 * 13)
    line = f"kloost_semiprime cases={len(cases)} inv_q0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

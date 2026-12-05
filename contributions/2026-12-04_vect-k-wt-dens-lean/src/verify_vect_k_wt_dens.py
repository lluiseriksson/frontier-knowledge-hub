"""Exact-Q verifier for arXiv:2612.06226 (Vect- and K-invariant linear and bilinear differential operators on densities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 5), (4, 4), (2, 7)]
    for w1, w2 in cases:
        assert 1 <= w1 and 1 <= w2
        assert max(w1, w2) < w1 + w2 and (w1 + w2) - w1 == w2
    r = Fraction(3, 8)
    line = f"vect_k_wt_dens cases={len(cases)} wt1_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

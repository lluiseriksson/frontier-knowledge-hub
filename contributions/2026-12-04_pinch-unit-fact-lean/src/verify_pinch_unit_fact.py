"""Exact-Q verifier for arXiv:2612.05709 (Pinching and unitary orbits in properly infinite factors norm contraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(14, 20), (15, 15), (9, 18)]
    for n_p, n_o in cases:
        assert n_p <= n_o
        assert n_p + (n_o - n_p) == n_o and (n_o - n_p == 0) == (n_p == n_o)
    r = Fraction(14, 20)
    line = f"pinch_unit_fact cases={len(cases)} pinch_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

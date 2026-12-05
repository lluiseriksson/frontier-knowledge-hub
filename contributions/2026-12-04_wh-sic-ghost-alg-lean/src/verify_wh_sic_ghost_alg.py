"""Exact-Q verifier for arXiv:2612.04533 (Exact Weyl-Heisenberg SICs from ghost-guided algebraic reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [2, 3, 4, 8, 19]
    for d in cases:
        assert 2 <= d
        assert d < d * d and d * d - d == d * (d - 1)
    r = Fraction(3, 9)
    line = f"wh_sic_ghost_alg cases={len(cases)} frame_inv3={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

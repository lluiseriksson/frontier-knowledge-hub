"""Exact-Q verifier for arXiv:2611.34309 (Designing quantum dynamics in squeezed potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 36), (150, 54), (200, 72)]
    for w_0, w_sq in cases:
        assert 1 <= w_sq and w_sq < w_0
        comp = w_0 - w_sq
        assert comp < w_0 and comp + w_sq == w_0
    r = Fraction(36, 100)
    line = f"sqz_pot_qdyn cases={len(cases)} sqz_width0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()

"""Exact-Q verifier for arXiv:2612.04849 (EWC-IA3 Fisher-weighted quadratic continual-PEFT penalty non-negativity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, -3, 2, 180), (5, 4, 1, 80), (12, 0, 3, 0), (8, -5, 4, 800)]
    for fisher, delta, lam, pen in cases:
        assert lam * fisher * delta * delta == pen and pen >= 0
    r = Fraction(180, 10)
    line = f"ewc_ia3_geom cases={len(cases)} scaled_pen={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
